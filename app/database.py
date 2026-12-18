import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#It reads the .env file from your project and loads its variables into the environment so Python can access them.
load_dotenv()


# read the databse URL
DATABASE_URL = os.getenv("DATABASE_URL")

#If URL not able to load , this will give clear message
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the .env file")

# Create SQLAlchemey engine
engine = create_engine(DATABASE_URL)


# SQLAlchemey session maker
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


#session management function. It handles opening the database session, closing it properly.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()