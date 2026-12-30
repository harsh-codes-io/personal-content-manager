from sqlalchemy.orm import Session
from sqlalchemy import select,or_
from app.models.tag import Tag



def create_tag(
    db:Session,
    name:str)->Tag:

    tag = Tag(name=name)

    db.add(tag)

    db.commit()

    db.refresh(tag)

    return tag


def get_tag_by_id(
    db:Session,
    tag_id:int)->Tag | None:

    return db.get(Tag,tag_id)


def get_all_tags(
    db:Session,
    offset:int = 0,
    limit:int = 10)-> list[Tag]:

    statement = select(Tag)

    statement = statement.offset(offset).limit(limit)

    return db.scalars(statement).all()


def delete_tag(
    db:Session,
    id:int)->Tag | None:

    tag = get_tag_by_id(db,id)

    if tag is None:
        return None

    db.delete(tag)

    db.commit()

    return tag
    
