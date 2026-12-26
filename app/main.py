from sqlalchemy.orm import Session
from fastapi import Depends

from fastapi import FastAPI
from fastapi import HTTPException

from app.database import get_db
from app.crud.content import create_content , get_content_by_id ,get_all_content,update_content,delete_content
from app.schemas.content import ContentCreate, ContentResponse,ContentUpdate


app = FastAPI(
    title="Personal Content Manager API",
    description="API to save and manage personal content",
    version="1.0.0"
)



@app.get("/")
def home():
    return {"message": "Personal Content Manager API is running"}




@app.post("/content", response_model=ContentResponse, status_code=201)
def create_new_content(
    content: ContentCreate,
    db: Session = Depends(get_db)
):
    return create_content(
        db=db,
        title=content.title,
        url=content.url,
        description=content.description
    )


@app.get("/content/{content_id}", response_model=ContentResponse)
def get_content(
    content_id: int,
    db: Session = Depends(get_db)
):
    content = get_content_by_id(db, content_id)

    if content is None:
        raise HTTPException(
            status_code=404,
            detail="Content not found"
        )

    return content



@app.get("/content", response_model=list[ContentResponse])
def get_all_contents(
    db: Session = Depends(get_db)
):
    return get_all_content(db)


@app.put("/content/{content_id}", response_model=ContentResponse)
def update_content(
    content_id: int,
    content: ContentUpdate,
    db: Session = Depends(get_db)
):
    updated_content = update_content(db, content_id, content)

    if updated_content is None:
        raise HTTPException(
            status_code=404,
            detail="Content not found"
        )

    return updated_content


@app.delete("/content/{content_id}")
def remove_content(
    content_id: int,
    db: Session = Depends(get_db)
):
    deleted_content = delete_content(db, content_id)

    if deleted_content is None:
        raise HTTPException(
            status_code=404,
            detail="Content not found"
        )

    return {
        "message": "Content deleted successfully",
        "deleted_id": deleted_content.id
    }


