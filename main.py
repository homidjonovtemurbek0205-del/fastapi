from fastapi import FastAPI, Response

app = FastAPI()

todos = []

@app.get("/todos")
def handle_get_todos():
    return todos


@app.post("/todos")
def handle_post_todo(todo: dict):

    todos.append(todo)

    return {
        "message": "OK"
    }


@app.delete("/todos/{id}")
def handle_delete_todo(id: int):

    global todos

    todo = [item for item in todos if item["id"] == id]

    if todo:

        todos = [
            item for item in todos
            if item["id"] != id
        ]

        return {
            "message": "OK"
        }

    return Response(status_code=404)