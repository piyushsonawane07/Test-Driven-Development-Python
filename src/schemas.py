from pydantic import BaseModel, Field

#Task
class TaskResponse(BaseModel):
    id: int
    title: str

    class ConfigDict:
        from_attributes = True

class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=1)

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)

#User
class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str

    class ConfigDict:
        from_attributes = True
