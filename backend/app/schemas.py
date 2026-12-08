from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from uuid import UUID

class CheckoutRequest(BaseModel):
    user_id: UUID
    product_id: UUID
    amount: float = Field(..., gt=0, description="Amount must be greater than zero")
    ip_address: str
    device_fingerprint: str

class Token(BaseModel):
    access_token: str
    token_type: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class RegisterRequest(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters")

class TransferAssessmentRequest(BaseModel):
    amount: float = Field(..., gt=0)
    typical_monthly_inflow: float = Field(0, ge=0)
    sender_previous_transfers: int = Field(0, ge=0)
    sender_is_registered_organisation: bool = False
    purpose_documented: bool = False
    sender_flagged: bool = False
    new_senders_24h: int = Field(0, ge=0)
    share_forwarded_24h: float = Field(0, ge=0, le=1)
    new_recipients_24h: int = Field(0, ge=0)
    reversal_requested: bool = False
