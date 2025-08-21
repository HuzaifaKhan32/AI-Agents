from pydantic import BaseModel

class MyDataType(BaseModel):
    is_query_about_hotel_or_greetings: bool
    is_query_about_hotel_owner_bank_account: bool
    is_query_about_hotel_staff: bool
    is_query_about_hotel_revenue: bool
    is_query_about_hotel_owner_address: bool
    reason: str