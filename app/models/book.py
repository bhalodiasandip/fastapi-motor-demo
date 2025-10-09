from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from bson import ObjectId

class Book(BaseModel):
    id: Optional[str] = None
    title: str
    author_id: str
    category_ids: List[str] = []
    stock: int

    # Validate that each category_id is a valid ObjectId string
    @field_validator("category_ids", mode="before")
    @classmethod
    def validate_category_ids(cls, v):
        if not isinstance(v, list):
            raise ValueError("category_ids must be a list")
        for cid in v:
            if not ObjectId.is_valid(cid):
                raise ValueError(f"Invalid category_id: {cid}")
        return v
