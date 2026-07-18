from sqlalchemy import Boolean, Column, Integer, String, Text

from app.database.base import Base
from app.models.common import TimestampMixin


class ServiceOffering(Base, TimestampMixin):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False, index=True)
    slug = Column(String(150), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=False)
    category = Column(String(100), nullable=False)
    display_order = Column(Integer, default=0, nullable=False)
    active = Column(Boolean, default=True, nullable=False)


class Solution(Base, TimestampMixin):
    __tablename__ = "solutions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False, index=True)
    slug = Column(String(150), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=False)
    active = Column(Boolean, default=True, nullable=False)


class Industry(Base, TimestampMixin):
    __tablename__ = "industries"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False, index=True)
    slug = Column(String(150), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=False)
    active = Column(Boolean, default=True, nullable=False)


class Resource(Base, TimestampMixin):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    slug = Column(String(200), unique=True, nullable=False, index=True)
    resource_type = Column(String(80), nullable=False)
    summary = Column(Text, nullable=False)
    url = Column(String(500), nullable=True)
    published = Column(Boolean, default=True, nullable=False)
