from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.category import Category

#create category 
def create_category(
    db:Session, 
    name:str,
    description:str | None = None
    ) -> Category:
    
    #create a new category object 
    new_category = Category(
        name=name,
        description=description
        )
    
    #add the new category to the session
    db.add(new_category)

    #Save changes to postrgreSQL
    db.commit()

    #Refresh the object to get database-generated values (like ID)
    db.refresh(new_category)

    #Return the new category
    return new_category




# ------------------Retrieve Functions------------------
# Retrieve(single category using id)

def get_category_by_id(
    db:Session,
    category_id:int
) -> Category | None:

    return db.get(Category, category_id)


#Retrieve(all categories)    
def get_all_category(
    db:Session,
    offset:int = 0,
    limit:int = 100
) -> list[Category]:

    statement = select(Category)

    statement= statement.offset(offset).limit(limit)

    return db.scalars(statement).all()


#update
def update_category(
    db:Session,
    category_id:int,
    name:str,
    description:str | None = None
) -> Category | None:

    category = get_category(db, category_id)
    if not category:
        return None

    category.name = name
    category.description = description

    db.commit()
    db.refresh(category)

    return category


#delete
def delete_category(
    db:Session,
    category_id:int
) -> Category | None:

    category = get_category(db, category_id)
    if not category:
        return None

    db.delete(category)
    db.commit()

    return category
    

    
    