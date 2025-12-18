import uuid
from datetime import datetime

from sqlalchemy import Index, PrimaryKeyConstraint, Column, UUID, String, DateTime, Text

from internal.extension.database_extension import db


class App(db.Model):
    __tablename__ = 'llm_app'
    __table_args__ = (
        PrimaryKeyConstraint('id', name="pk_app_id"),
        Index('idx_app_account_id', 'account_id'),
    )

    id = Column(UUID, default=uuid.uuid4, primary_key=True)
    account_id = Column(UUID, nullable=False)
    name = Column(String(255), default="", nullable=False)
    icon = Column(String(255), default="", nullable=False)
    description = Column(Text, default="", nullable=False)
    status = Column(String(255), default="", nullable=False)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
