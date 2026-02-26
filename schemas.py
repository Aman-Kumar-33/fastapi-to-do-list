from pydantic import BaseModel

# 1. Base Schema
# Contains the common attributes used when creating or reading a To-Do.
class TodoBase(BaseModel):
    title: str
    description: str | None = None

# 2. Create Schema
# Used specifically for the POST request when creating a new To-Do.
# We inherit from TodoBase, so we get 'title' and 'description' automatically.
class TodoCreate(TodoBase):
    pass

# 3. Read/Return Schema
# Used for returning data to the user. It includes the database-generated ID and completion status.
class Todo(TodoBase):
    id: int
    is_completed: bool

    # Replaced 'class Config:' with Pydantic V2 syntax
    model_config = {"from_attributes": True}