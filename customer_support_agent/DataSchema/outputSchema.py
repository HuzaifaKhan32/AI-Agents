from pydantic import BaseModel

class OuputTypeSchema(BaseModel):
    is_agent_response_good: bool
    is_agent_response_in_good_lannguage: bool
    is_agent_response_polite: bool
    resoning: str