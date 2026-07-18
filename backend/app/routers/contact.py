from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from ..schemas.contact import ContactCreate
from ..schemas.contact import ContactRead
from ..services.contact_service import ContactService

router = APIRouter(tags=["contact"])


@router.post("/api/v1/contact", response_model=ContactRead, status_code=status.HTTP_201_CREATED)
@router.post("/api/contact", response_model=ContactRead, status_code=status.HTTP_201_CREATED)
def submit_contact(payload: ContactCreate, db: Session = Depends(get_db)) -> ContactRead:
    return ContactService(db).submit_contact(payload)
