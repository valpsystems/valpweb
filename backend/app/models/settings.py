from sqlalchemy import Column, Integer, String, Text

from app.database.base import Base
from app.models.common import TimestampMixin


class AppSetting(Base, TimestampMixin):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(120), unique=True, nullable=False, index=True)
    value = Column(Text, nullable=False)
    description = Column(String(255), nullable=True)
