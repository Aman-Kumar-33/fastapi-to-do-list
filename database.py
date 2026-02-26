from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Define the SQLite database URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

# 2. Create the SQLAlchemy engine
# Note: check_same_thread is needed only for SQLite to allow multiple threads (like FastAPI requests) to use the same connection.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a SessionLocal class
# Each instance of this class will be a database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create a Base class
# We will inherit from this class to create each of the database models (the ORM classes).
Base = declarative_base()