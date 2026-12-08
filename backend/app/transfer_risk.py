"""Context-aware assessment of money RECEIVED into a mobile-money account.

A large amount, or a low balance before it, is unusual but is not evidence of
fraud (it may be a fundraiser, a gift or a payout). Only warning signs about the
source, or about what happens to the money afterwards, cause a hold. The balance
is deliberately not an input.

The thresholds are illustrative starting points. They have not been calibrated
on real data. Legal reporting duties apply separately and are not covered here.
"""
from dataclasses import dataclass

ALLOW = "ALLOW"
ASK_CONTEXT = "ASK_CONTEXT"          # money stays usable, ask where it came from
HOLD_FOR_REVIEW = "HOLD_FOR_REVIEW"  # a person decides, never an automatic block

UNUSUAL_MULTIPLE = 5              # times the usual monthly money in
UNUSUAL_WITHOUT_HISTORY = 40_000  # KES, for accounts with no history
KNOWN_SENDER_TRANSFERS = 3
MANY_NEW_SENDERS = 5
FORWARDED_SHARE = 0.7
FORWARDED_RECIPIENTS = 3


@dataclass(frozen=True)
class TransferFacts:
    amount: float
    typical_monthly_inflow: float = 0.0
    sender_previous_transfers: int = 0
    sender_is_registered_organisation: bool = False
    purpose_documented: bool = False
    sender_flagged: bool = False
    new_senders_24h: int = 0
    share_forwarded_24h: float = 0.0
    new_recipients_24h: int = 0
    reversal_requested: bool = False


def assess_transfer(facts: TransferFacts) -> dict:
    hold, ask, trust = [], [], []

    if facts.sender_flagged:
        hold.append("The sender is already flagged for fraud.")
    if (facts.share_forwarded_24h >= FORWARDED_SHARE
            and facts.new_recipients_24h >= FORWARDED_RECIPIENTS):
        hold.append(
            f"{facts.share_forwarded_24h:.0%} of the money left within 24 hours "
            f"to {facts.new_recipients_24h} new recipients."
        )

    if facts.sender_previous_transfers >= KNOWN_SENDER_TRANSFERS:
        trust.append("The sender has paid this account before.")
    if facts.sender_is_registered_organisation:
        trust.append("The sender is a registered organisation.")
    if facts.purpose_documented:
        trust.append("The purpose of the money is documented.")

    usual = facts.typical_monthly_inflow
    unusual = (facts.amount >= usual * UNUSUAL_MULTIPLE if usual > 0
               else facts.amount >= UNUSUAL_WITHOUT_HISTORY)

    if unusual and not trust:
        ask.append("The amount is unusual for this account and its source is unknown.")
    if facts.new_senders_24h >= MANY_NEW_SENDERS and not facts.purpose_documented:
        ask.append(f"{facts.new_senders_24h} new senders in 24 hours. This can be a fundraiser.")
    if facts.reversal_requested:
        ask.append("A reversal was requested. Verify it through the provider's official process.")

    decision = HOLD_FOR_REVIEW if hold else ASK_CONTEXT if ask else ALLOW
    return {
        "decision": decision,
        "unusual_amount": unusual,
        "warnings": hold + ask,
        "reassurances": trust,
    }
