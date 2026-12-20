from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text,Boolean,false,true,func
from sqlalchemy.orm import Mapped, mapped_column ,relationship

from app.models.base import Base


class Content(Base):
    __tablename__ = "content"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(250),
        nullable=False
    )

    url: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    content_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    source: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    published_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    category_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("categories.id"),
        nullable=True
    )

    is_favorite: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default=false(),
        nullable=False
    )



    #adding relationship 
    '''Remember
    back_populates connects the two attributes:
    - Content.category ↔ Category.contents
    - Both names must match the corresponding attribute in the other model.
    '''
    category: Mapped["Category | None"] = relationship(
    back_populates="contents"
    )