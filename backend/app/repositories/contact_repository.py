from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.contact import Contact
from app.schemas.contact import ContactCreate


class ContactRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, payload: ContactCreate) -> Contact:
        contact = Contact(**payload.model_dump())
        self.db.add(contact)
        self.db.commit()
        self.db.refresh(contact)
        return contact

    def list_recent(self, limit: int = 25) -> list[Contact]:
        statement = select(Contact).order_by(Contact.created_at.desc()).limit(limit)
        return list(self.db.scalars(statement).all())

    def count_all(self) -> int:
        return len(list(self.db.scalars(select(Contact.id)).all()))

    def count_new(self) -> int:
        return len(list(self.db.scalars(select(Contact.id).where(Contact.status == "new")).all()))
