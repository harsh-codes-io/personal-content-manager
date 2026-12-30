from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field , field_validator


# Data models for tags

# Data allowed when creating a tag
class TagCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)

    @field_validator("name",mode="before")
    @classmethod
    def clean_name(cls, value):
        if isinstance(value, str):
            value = value.strip().lower()

            if not value:
                raise ValueError("Tag name cannot be empty")
        
        
        return value


# Data returned when getting a tag
class TagResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)