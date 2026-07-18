from pydantic import BaseModel

from app.schemas.contact import ContactRead


class DashboardSummary(BaseModel):
    total_contacts: int
    new_contacts: int
    total_blogs: int
    published_blogs: int
    total_users: int
    recent_contacts: list[ContactRead]
