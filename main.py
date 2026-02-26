from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import SessionLocal, engine

# 1. Create the database tables
# This tells SQLAlchemy to create the 'todos' table in SQLite if it doesn't exist.
models.Base.metadata.create_all(bind=engine)

# 2. Initialize the FastAPI app
app = FastAPI(title="To-Do API")

# --- CORS Configuration ---
# This allows external web pages (like a React or vanilla JS frontend) to make requests to our API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (change to your frontend URL in production)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Allows all headers
)
# --------------------------

# 3. Dependency to get the database session
# Ensures each request gets its own isolated database session that closes when the request is done.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- ROUTES ---

@app.get("/")
def read_root():
    """Root endpoint to verify the API is running."""
    return {"message": "Welcome to the To-Do API! Navigate to /docs to see the interface."}

@app.post("/todos/", response_model=schemas.Todo)
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    """Create a new to-do item."""
    return crud.create_todo(db=db, todo=todo)

@app.get("/todos/", response_model=list[schemas.Todo])
def read_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve a list of to-do items."""
    todos = crud.get_todos(db, skip=skip, limit=limit)
    return todos

@app.get("/todos/{todo_id}", response_model=schemas.Todo)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    """Retrieve a specific to-do item by its ID."""
    db_todo = crud.get_todo(db, todo_id=todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="To-do not found")
    return db_todo

@app.put("/todos/{todo_id}", response_model=schemas.Todo)
def update_todo(todo_id: int, is_completed: bool, db: Session = Depends(get_db)):
    """Update the completion status of a to-do item."""
    db_todo = crud.update_todo_status(db, todo_id=todo_id, is_completed=is_completed)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="To-do not found")
    return db_todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """Delete a to-do item."""
    db_todo = crud.delete_todo(db, todo_id=todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="To-do not found")
    return {"message": "To-do deleted successfully"}