from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field , field_validator

# Data required when creating content
class ContentCreate(BaseModel):
    title: str = Field(min_length=3,max_length=250)
    url: str = Field(min_length=1)
    description: str | None = Field(default=None,max_length=1000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value):
        return value.strip()


# Data allowed when updating content
class ContentUpdate(BaseModel):
    title: str | None = Field(default=None,min_length=3,max_length=250)
    url: str | None = Field(default=None,min_length=1)
    description: str | None = Field(default=None,max_length=1000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value):
        return value.strip() if value is not None else None


# Data allowed when replacing content (full replacement)
class ContentReplace(BaseModel):
    title: str = Field(min_length=3, max_length=250)
    url: str = Field(min_length=1)
    description: str | None = Field(default=None, max_length=1000)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value):
        return value.strip()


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
    
    #allows Pydantic to read these values directly from your SQLAlchemy Category object.
    model_config = ConfigDict(from_attributes=True)