from fastapi import FastAPI , Path
from pydantic import BaseModel , Field
from typing import List ,Dict,Literal,Annotated,Optional
import json
 
app = FastAPI()
class To_Do(BaseModel):
    id:Annotated[int , Field(..., description='personal id of the user')]
    title: Annotated[str , Field(... , description='title of task')]
    description: Annotated[str , Field(... , description='description of task')]
    status: Annotated[Literal['completed','pending'], Field(... , description='staus of task')]
    priority : Annotated[Literal['high','medium','low'] , Field(... , description= ' priority of task')]

def load_data():
    with open('task.json','r')as f:
        tasks= json.load(f)
    return tasks

def save_data(tasks):
    with open("task.json", "w") as f:
        json.dump(tasks, f, indent=4)
    

@app.post('/tasks')
def add_task(task: To_Do):
    tasks=load_data()
    tasks.append(task.model_dump())
    save_data(tasks)
    return task

@app.get('/viewalltasks')
def view_tasks():
    tasks= load_data()
    return tasks


@app.get('/viewtask/{task_id}')
def view_task(task_id: int = Path(..., description="Task ID", examples=1001)):
    tasks = load_data()
    for task in tasks:
        if task['id'] == task_id:
            return task
    return {'message':'Task not found'}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: To_Do):
    tasks = load_data()
    for i in range(len(tasks)):
        if tasks[i]["id"] == task_id:
            tasks[i] = updated_task.model_dump()
            save_data(tasks)
            return tasks[i]
    return {"message": "Task not found"}

@app.delete('/deletetask/{task_id}')
def delete_task(task_id:int):
    tasks = load_data()
    for task in tasks:
        if task['id'] == task_id:
            tasks.remove(task)
            save_data(tasks)
        return{'message':'Task Deleted'}
    return{'message':'task not found'}

@app.get("/tasks/status/{status}")
def get_tasks_by_status(status: str):
    tasks = load_data()
    result = []
    if status not in ["completed", "pending"]:
        return {"message": "Invalid status"}
    for task in tasks:
        if task["status"] == status:
            result.append(task)
        
    return result