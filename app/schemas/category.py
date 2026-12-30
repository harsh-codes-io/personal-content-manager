from datetime import datetime
from pydantic import BaseModel,ConfigDict,Field,field_validator


# Data allowed when creating a category
class CategoryCreate(BaseModel):
    name: str = Field(min_length=2,max_length=100)
    description: str | None = Field(default=None,max_length=500)

    # Cleaning function
    @field_validator("name")
    @classmethod
    def clean_name(cls, value):
        return value.strip()


class CategoryUpdate(BaseModel):
    name: str | None = Field(default=None,min_length=2,max_length=100)
    description: str | None = Field(default=None,max_length=500)

    @field_validator("name")
    @classmethod
    def clean_name(cls, value):
        return value.strip()
    

#defines what the API returns
class CategoryResponse(BaseModel):

    #allows Pydantic to read these values directly from your SQLAlchemy Category object.
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    created_at: datetime
