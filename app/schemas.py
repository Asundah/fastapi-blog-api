from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PostCreate(BaseModel):
    title: str
    content: str
    author: str
    published: Optional[bool] = False

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    published: Optional[bool] = None

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    author: str
    published: bool
    created_at: datetime

    class Config:
        # Allow SQLALchemy models to be converted
        orm_mode = True
        