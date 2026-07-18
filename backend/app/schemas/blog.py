from datetime import datetime

from pydantic import BaseModel, Field


class BlogCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    slug: str = Field(min_length=3, max_length=255)
    summary: str | None = None
    content: str = Field(min_length=10)
    author: str = Field(min_length=2, max_length=255)
    published: bool = False


class BlogRead(BaseModel):
    id: int
    title: str
    slug: str
    summary: str | None
    author: str
    published: bool
    published_at: datetime | None

    model_config = {"from_attributes": True}
