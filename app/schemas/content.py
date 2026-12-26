from datetime import datetime
from pydantic import BaseModel, ConfigDict

# Data required when creating content
class ContentCreate(BaseModel):
    title: str
    url: str
    description: str | None = None


# Data allowed when updating content
class ContentUpdate(BaseModel):
    title: str | None = None
    url: str | None = None
    description: str | None = None

# Data returned by the API
class ContentResponse(BaseModel):
    id: int
    title: str
    url: str
    description: str | None
    content_type: str | None
    source: str | None
    is_favorite: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)