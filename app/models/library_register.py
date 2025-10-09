# app/models/library_register.py
from pydantic import BaseModel, Field, field_validator
from bson import ObjectId
from datetime import datetime
from typing import Optional

class LibraryRegister(BaseModel):
    id: Optional[str] = None
    book_id: str = Field(..., description="24-char ObjectId string of the book")
    user_id: str = Field(..., description="24-char ObjectId string of the user")
    issued_at: datetime
    returned_at: Optional[datetime] = None

    # Validate that book_id and user_id are valid ObjectId strings
    @field_validator("book_id", "user_id")
    def validate_object_id(cls, v: str, info):
        if not ObjectId.is_valid(v):
            raise ValueError(f"Invalid {info.field_name}: must be a valid 24-character ObjectId")
        return v
    