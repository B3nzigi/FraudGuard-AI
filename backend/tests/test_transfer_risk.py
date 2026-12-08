import unittest

from app.transfer_risk import (
    ALLOW, ASK_CONTEXT, HOLD_FOR_REVIEW, TransferFacts, assess_transfer,
)


def decide(**facts):
    facts.setdefault("amount", 500_000)
    facts.setdefault("typical_monthly_inflow", 3_000)
    return assess_transfer(TransferFacts(**facts))["decision"]


class TransferRiskTests(unittest.TestCase):
    def test_large_amount_from_unknown_source_asks_instead_of_holding(self):
        self.assertEqual(decide(), ASK_CONTEXT)

    def test_goodwill_from_registered_organisation_is_allowed(self):
        self.assertEqual(decide(sender_is_registered_organisation=True), ALLOW)

    def test_known_sender_is_allowed(self):
        self.assertEqual(decide(sender_previous_transfers=3), ALLOW)
        self.assertEqual(decide(sender_previous_transfers=2), ASK_CONTEXT)

    def test_documented_fundraiser_with_many_senders_is_allowed(self):
        self.assertEqual(decide(new_senders_24h=40, purpose_documented=True), ALLOW)

    def test_undocumented_many_senders_asks(self):
        self.assertEqual(decide(amount=500, new_senders_24h=5), ASK_CONTEXT)

    def test_paying_one_hospital_is_not_pass_through(self):
        self.assertEqual(
            decide(purpose_documented=True, share_forwarded_24h=1.0, new_recipients_24h=1),
            ALLOW,
        )

    def test_rapid_split_to_new_recipients_is_held(self):
        self.assertEqual(decide(share_forwarded_24h=0.7, new_recipients_24h=3), HOLD_FOR_REVIEW)

    def test_paperwork_does_not_override_a_warning(self):
        self.assertEqual(decide(sender_flagged=True, purpose_documented=True), HOLD_FOR_REVIEW)

    def test_reversal_request_asks_for_verification(self):
        self.assertEqual(decide(amount=500, reversal_requested=True), ASK_CONTEXT)

    def test_ordinary_amount_is_allowed(self):
        self.assertEqual(decide(amount=30), ALLOW)

    def test_new_account_uses_fixed_threshold(self):
        self.assertEqual(decide(amount=39_999, typical_monthly_inflow=0), ALLOW)
        self.assertEqual(decide(amount=40_000, typical_monthly_inflow=0), ASK_CONTEXT)


if __name__ == "__main__":
    unittest.main()
