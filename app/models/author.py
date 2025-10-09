from pydantic import BaseModel
from typing import Optional

class Author(BaseModel):
    id: Optional[str] = None
    name: str
    bio: Optional[str] = None
