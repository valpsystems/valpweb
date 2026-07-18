from sqlalchemy.orm import Session

from app.repositories.contact_repository import ContactRepository
from app.schemas.contact import ContactCreate
from app.models.contact import Contact


class ContactService:
    def __init__(self, db: Session) -> None:
        self.repository = ContactRepository(db)

    def submit_contact(self, payload: ContactCreate) -> Contact:
        return self.repository.create(payload)
