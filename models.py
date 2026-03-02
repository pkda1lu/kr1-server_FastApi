from pydantic import BaseModel, Field, field_validator
import re

class User(BaseModel):
    name: str
    id: int

class UserAge(BaseModel):
    name: str
    age: int

class UserResponse(UserAge):
    is_adult: bool

class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_slang(cls, v: str) -> str:
        prohibited_words = ["кринж", "рофл", "вайб"]
        for word in prohibited_words:
            if any(re.search(word, v, re.IGNORECASE) for word in prohibited_words):
                raise ValueError("Использование недопустимых слов")
        return v
