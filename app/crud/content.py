from sqlalchemy.orm import Session
from sqlalchemy import select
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
def get_all_content(db: Session) -> list[Content]:
    # """Retrieve all content from the database.

    # return db.query(Content).all() -- older method

    return db.scalars(select(Content)).all()  #-- New method

    # select(Content) constructs a SELECT statement.
    # db.scalars() executes it and extracts the Content objects from the result.
    # .all() returns them as a list.



# ------------------Update Function------------------
def update_content(
    db: Session,
    content_id: int,
    title: str | None = None,
    url: str | None = None,
    description: str | None = None
) -> Content | None:

    # 1. First, retrieve the content to update
    content = get_content_by_id(db, content_id)

    if content is None:
        return None  # Return None if content is not found

    # 2. Update fields if new values are provided
    if title is not None:
        content.title = title

    if url is not None:
        content.url = url

    if description is not None:
        content.description = description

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



   


    

    