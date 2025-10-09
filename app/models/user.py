from pydantic import BaseModel
from typing import Optional, Literal

class User(BaseModel):
    id: Optional[str] = None
    name: str
    user_type: Literal["teacher", "student"]
