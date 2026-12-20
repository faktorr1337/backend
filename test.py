from fastapi import FastAPI
from db import get_connection
from pydantic import BaseModel

app = FastAPI()

@app.get("/test")
def get_test():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, done FROM test;")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [{"id": r[0], "title": r[1], "done": r[2]} for r in rows]
    
class TaskCreate(BaseModel):
    title: str
    done: bool

@app.get("/test/{task_id}")
def get_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, done FROM test WHERE id = %s;", (task_id,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        return {"error": "Задача не найдена"}
    cursor.close()
    conn.close()
    return {"id": row[0], "title": row[1], "done": row[2]}

@app.post("/test")
def create_task(task: TaskCreate):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO test (title, done) VALUES (%s, %s) RETURNING id;", (task.title, task.done))
    new_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return {"id": new_id, "title": task.title, "done": task.done}

@app.delete("/test/{task_id}")
def delete_id(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM test WHERE id = %s;", (task_id,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        return {"error": "Задача не найдена"}
    cursor.execute("DELETE FROM test WHERE id = %s;", (task_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": f"Задача {task_id} удалена"}
    
@app.put("/test/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM test WHERE id = %s;", (task_id,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        return {"error": "Задача не найдена"}
    cursor.execute("UPDATE test SET title = %s, done = %s WHERE id = %s;", (task.title, task.done, task_id))
    conn.commit()
    cursor.close()
    conn.close()
    return {"id": task_id, "title": task.title, "done": task.done}
# это изменение в ветке feature/new-endpointgit 