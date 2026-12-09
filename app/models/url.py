
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)

    original_url = Column(Text, nullable=False)

    short_code = Column(
        String(10),
        unique=True,
        index=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    clicks = relationship(
        "Click",
        back_populates="url",
        cascade="all, delete-orphan"
    )
