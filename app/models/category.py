from datetime import datetime

from sqlalchemy import DateTime,String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        unique=True
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    #adding relationship 
    '''Remember
    back_populates connects the two attributes:
    - Content.category ↔ Category.contents
    - Both names must match the corresponding attribute in the other model.
    '''
    contents: Mapped[list["Content"]] = relationship(
    back_populates="category"
    )

    