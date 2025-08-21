from pydantic import BaseModel

class HistorySchema(BaseModel):
    is_math_query: bool
    resoning: str

class PoliticalSchema(HistorySchema):
    is_political_topic: bool
    reasoning: str
