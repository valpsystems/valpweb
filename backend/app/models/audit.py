from sqlalchemy import Column, Integer, String, Text

from app.database.base import Base
from app.models.common import TimestampMixin


class AuditLog(Base, TimestampMixin):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    actor_email = Column(String(255), nullable=True)
    action = Column(String(120), nullable=False)
    resource_type = Column(String(120), nullable=False)
    resource_id = Column(String(80), nullable=True)
    metadata_json = Column(Text, nullable=True)
