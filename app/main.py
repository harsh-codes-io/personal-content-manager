from sqlalchemy.orm import Session
from fastapi import Depends

from fastapi import FastAPI,Query
from fastapi import HTTPException

from app.database import get_db
from app.crud.content import create_content , get_content_by_id ,get_all_content,update_content,delete_content
from app.crud.category import create_category , get_category_by_id ,get_all_category,update_category,delete_category
from app.crud.tag import create_tag , get_tag_by_id ,get_all_tags,delete_tag
from app.schemas.content import ContentCreate, ContentResponse,ContentUpdate,ContentReplace
from app.schemas.category import CategoryCreate, CategoryResponse,CategoryUpdate
from app.schemas.tag import TagCreate, TagResponse


app = FastAPI(
    title="Personal Content Manager API",
    description="API to save and manage personal content",
    version="1.0.0"
)



@app.get("/")
def home():
    return {"message": "Personal Content Manager API is running"}



#-------------------------content endpoints-------------------------#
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
    db: Session = Depends(get_db),
    source: str | None = None,
    is_favourite: bool | None = None,
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    sort_by: str = Query(
        default="created_at",
        pattern="^(title|created_at|updated_at)$"),
    order: str = Query(default="desc", pattern="^(asc|desc)$"),
    search: str | None = Query(default=None,min_length=2)
):
    return get_all_content(
        db=db, 
        source=source, 
        is_favourite= is_favourite,
        limit=limit,
        offset=offset,
        sort_by=sort_by,
        order=order,
        search=search)


@app.put("/content/{content_id}", response_model=ContentResponse)
def update_existing_content(
    content_id: int,
    content: ContentReplace,
    db: Session = Depends(get_db)
):
    update_data = content.model_dump()
    
    updated_content = update_content(
        db=db,
        content_id=content_id,
        update_data=update_data
    )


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


@app.patch("/content/{content_id}", response_model=ContentResponse)
def patch_content(
    content_id: int,
    content_data: ContentUpdate,
    db: Session = Depends(get_db)
):
    update_data = content_data.model_dump(exclude_unset=True)

    updated_content = update_content(
        db=db,
        content_id=content_id,
        update_data=update_data
    )

    if updated_content is None:
        raise HTTPException(status_code=404, detail="Content not found")

    return updated_content

#------------------------------------------------------------------------------#






#-------------------------category endpoints-------------------------#

@app.post("/categories", response_model=CategoryResponse, status_code=201)
def create_new_category(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):
    return create_category(
        db=db,
        name=category.name,
        description=category.description
    )


@app.get("/categories/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = get_category_by_id(db, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return category



@app.get("/categories", response_model=list[CategoryResponse])
def get_all_categories(
    db: Session = Depends(get_db)
):
    return get_all_category(db)



@app.put("/categories/{category_id}", response_model=CategoryResponse)
def update_existing_category(
    category_id: int,
    category: CategoryUpdate,
    db: Session = Depends(get_db)
):
    updated_category = update_category(
    db=db,
    category_id=category_id,
    name=category.name,
    description=category.description)

    if updated_category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return updated_category


@app.delete("/categories/{category_id}")
def remove_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    deleted_category = delete_category(db, category_id)

    if deleted_category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return {
        "message": "Category deleted successfully",
        "deleted_id": deleted_category.id
    }

#------------------------------------------------------------------------------#





#-------------------------tag endpoints-------------------------#

@app.post("/tags", response_model=TagResponse, status_code=201)
def create_new_tag(
    tag: TagCreate,
    db: Session = Depends(get_db)
):
    return create_tag(
        db=db,
        name=tag.name
    )


@app.get("/tags/{tag_id}", response_model=TagResponse)
def get_tag(
    tag_id: int,
    db: Session = Depends(get_db)
):
    tag = get_tag_by_id(db, tag_id)

    if tag is None:
        raise HTTPException(
            status_code=404,
            detail="Tag not found"
        )

    return tag


@app.get("/tags", response_model=list[TagResponse])
def get_all_tag(
    db: Session = Depends(get_db)
):
    return get_all_tags(db)



@app.delete("/tags/{tag_id}")
def remove_tag(
    tag_id: int,
    db: Session = Depends(get_db)
):
    deleted_tag = delete_tag(db, tag_id)

    if deleted_tag is None:
        raise HTTPException(
            status_code=404,
            detail="Tag not found"
        )

    return {
        "message": "Tag deleted successfully",
        "deleted_id": deleted_tag.id
    }




