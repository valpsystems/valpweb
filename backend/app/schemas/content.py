from pydantic import BaseModel


class PublicItem(BaseModel):
    id: int
    name: str
    slug: str
    description: str


class ResourceRead(BaseModel):
    id: int
    title: str
    slug: str
    resource_type: str
    summary: str
    url: str | None = None


class HomeResponse(BaseModel):
    hero: dict[str, str]
    services: list[PublicItem]
    solutions: list[PublicItem]
    industries: list[PublicItem]
    metrics: list[dict[str, str]]
