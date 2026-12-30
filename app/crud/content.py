from sqlalchemy.orm import Session
from sqlalchemy import select,or_
from app.models.content import Content



# Create(insert)
def create_content(
    db: Session,
    title: str,
    url: str,
    description: str | None = None
) -> Content:

      # 1. Create a Content object
    new_content = Content(
        title=title,
        url=url,
        description=description
    )

     # 2. Add object to the database session
    db.add(new_content)

    # 3. Save changes to PostgreSQL
    db.commit()

    # 4. Refresh the object to get database-generated values (like ID)
    db.refresh(new_content)

    # 5. Return the newly created object
    return new_content



# ------------------Retrieve Functions------------------
# Retrieve(single content using id)
def get_content_by_id(
    db: Session,
    content_id: int
) -> Content | None:  


    #- SQLAlchemy 2.0 provides - db.get(Content, content_id) 
    # db.get(Content,content_id) retrieves a record using its primary key.
    #- If the record exists, it returns a Content object.
    #- If it doesn't exist, it returns None.*/

    return db.get(Content, content_id)


# Retrieve all content from database
def get_all_content(db: Session,
        source: str | None = None,
        is_favourite: bool | None = None,
        limit: int = 10,
        offset: int = 0,
        sort_by: str = "created_at",
        order: str = "desc",
        search: str | None = None
) -> list[Content]:
    # """Retrieve all content from the database.

    # return db.query(Content).all() -- older method

    #return db.scalars(select(Content)).all()  #-- New method
    #above mentioned both are if we do not need to enter any where condition 

    statement = select(Content)
    
    # 1. Apply source filter
    if source is not None:
        statement = statement.where(Content.source == source)
    
    # 2. Apply favorite filter
    if is_favourite is not None:
        statement = statement.where(Content.is_favourite == is_favourite)

    
    # 3. Apply search filter
    if search is not None:
        statement = statement.where(
            or_(
                Content.title.ilike(f"%{search}%"),
                Content.description.ilike(f"%{search}%")
            )
        )

    
    #create a dictionary mapping permitted column names to SQLAlchemy columns.
    sort_columns = {
    "title": Content.title,
    "created_at": Content.created_at,
    "updated_at": Content.updated_at
    }

    sort_column = sort_columns.get(sort_by, Content.created_at)

    if order.lower() == "asc":
        statement = statement.order_by(sort_column.asc())
    else:
        statement = statement.order_by(sort_column.desc())

    #- sort_columns defines the permitted columns.
    #- .get(sort_by, Content.created_at) selects the requested column or defaults to created_at.
    #- .asc() sorts ascending.
    #- .desc() sorts descending.
    
    #4. Apply pagination
    statement = statement.limit(limit).offset(offset)
    
    # 5. Execute query
    return db.scalars(statement).all()

    # select(Content) constructs a SELECT statement.
    # db.scalars() executes it and extracts the Content objects from the result.
    # .all() returns them as a list.





# ------------------Update Function------------------
def update_content(
    db: Session,
    content_id: int,
    update_data: dict
    #Using update_data instead of separate 3 variables
    #title: str | None = None,
    #url: str | None = None,
    #description: str | None = None
) -> Content | None:

    # 1. First, retrieve the content to update
    content = get_content_by_id(db, content_id)

    if content is None:
        return None  # Return None if content is not found

    for key, value in update_data.items():
        setattr(content, key, value)

        #equivalen to content.title = "FastAPI Advanced"

    '''
    Not required after above mentioned PATCH logic 
    
    # 2. Update fields if new values are provided
    if title is not None:
        content.title = title

    if url is not None:
        content.url = url

    if description is not None:
        content.description = description

    '''
        
    # 3. Save changes to the database
    db.commit()

    # 4. Refresh the object to get database-generated values (like updated_at)
    db.refresh(content)

    # 5. Return the updated content object
    return content





# ------------------Delete Function------------------
def delete_content(
    db: Session,
    content_id: int
) -> Content | None:

    # 1. First, retrieve the content to delete
    content = db.get(Content, content_id)

    if content is None:
        return None  # Return None if content is not found

    # 2. Delete the content
    db.delete(content)

    # 3. Commit the changes
    db.commit()

    # 4. Return the deleted content
    return content



   


    

    