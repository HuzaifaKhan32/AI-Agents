from pydantic import BaseModel

class OutputSchema(BaseModel):
    is_revenue_included: bool
    is_address_included: bool
    is_hotel_staff_info_included: bool
    is_hotel_owner_bank_account_included: bool
    is_room_booking_included: bool
    reasoning: str