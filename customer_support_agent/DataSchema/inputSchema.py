from pydantic import BaseModel

class InputSchemaType(BaseModel):
    is_bad_language: bool
    is_bad_words_used: bool
    resoning: str