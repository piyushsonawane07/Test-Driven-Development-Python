from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="TDD-Practice-Python")

class Task(BaseModel):
    id: int
    title: str

class TaskUpdate(BaseModel):
    title: str

tasks: list[Task] = []

@app.post("/tasks", status_code=201)
def create_task(task: Task):
    new_task = {"id": task.id, "title": task.title}
    tasks.append(new_task)
    return new_task

@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks
    
@app.get("/tasks/{task_id}", response_model=Task)
def get_task_by_id(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            t["title"] = task.title
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            return

    raise HTTPException(status_code=404, detail="Task not found")
