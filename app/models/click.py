
from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey
from sqlalchemy import func
from sqlalchemy.orm import relationship

from app.core.database import Base


class Click(Base):
    __tablename__ = "clicks"

    id = Column(Integer, primary_key=True, index=True)

    url_id = Column(
        Integer,
        ForeignKey("urls.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    clicked_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    referrer = Column(Text, nullable=True)

    url = relationship(
        "URL",
        back_populates="clicks"
    )
