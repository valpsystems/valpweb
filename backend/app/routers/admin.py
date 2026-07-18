from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.blog import BlogPost
from app.models.contact import Contact
from app.models.user import User
from app.repositories.contact_repository import ContactRepository
from app.schemas.admin import DashboardSummary
from app.schemas.contact import ContactRead

router = APIRouter(prefix="/api/v1/admin", tags=["admin"])


@router.get("/dashboard", response_model=DashboardSummary)
def dashboard(db: Session = Depends(get_db)) -> DashboardSummary:
    contacts = ContactRepository(db)
    return DashboardSummary(
        total_contacts=contacts.count_all(),
        new_contacts=contacts.count_new(),
        total_blogs=len(list(db.scalars(select(BlogPost.id)).all())),
        published_blogs=len(list(db.scalars(select(BlogPost.id).where(BlogPost.published.is_(True))).all())),
        total_users=len(list(db.scalars(select(User.id)).all())),
        recent_contacts=contacts.list_recent(limit=5),
    )


@router.get("/contacts", response_model=list[ContactRead])
def list_contacts(db: Session = Depends(get_db)) -> list[Contact]:
    return ContactRepository(db).list_recent(limit=100)
