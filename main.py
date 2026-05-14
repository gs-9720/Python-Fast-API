from fastapi import FastAPI,WebSocket,WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from services.web_socket_connection import ConnectionManager
# from routes.todos_route import todo_api_router
from routes import inventory, users, project, auth,subprojects,project_sprint,sprint_task,history,project_users,product_owner

app = FastAPI(swagger_ui_parameters={"syntaxHighlight.theme": "obsidian"})
manager = ConnectionManager()
origins = [
    "http://localhost:4200",
    "https://localhost:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.include_router(todo_api_router)
app.include_router(inventory.router)
app.include_router(auth.router, tags=['Auth'], prefix='/api/auth')
app.include_router(users.router,prefix='/api')
app.include_router(project.router,prefix='/api')
app.include_router(subprojects.router,prefix='/api')
app.include_router(project_sprint.router,prefix='/api')
app.include_router(sprint_task.router,prefix='/api')
app.include_router(history.router,prefix='/api')
app.include_router(project_users.router,prefix='/api')
app.include_router(product_owner.router,prefix='/api')
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(data)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"left the chat")

html = """
<!DOCTYPE html>
<html>
    <head>
        <title>Chat</title>
    </head>
    <body>
        <h1>WebSocket Chat</h1>
        <form action="" onsubmit="sendMessage(event)">
            <input type="text" id="messageText" autocomplete="off"/>
            <button>Send</button>
        </form>
        <ul id='messages'>
        </ul>
        <script>
            var ws = new WebSocket("ws://localhost:8000/ws");
            ws.onmessage = function(event) {
                console.log(event)
                var messages = document.getElementById('messages')
                var message = document.createElement('li')
                var content = document.createTextNode(event.data)
                message.appendChild(content)
                messages.appendChild(message)
            };
            function sendMessage(event) {
                var input = document.getElementById("messageText")
                ws.send(input.value)
                input.value = ''
                event.preventDefault()
            }
        </script>
    </body>
</html>
"""


@app.get("/ws/test")
async def get():
    return HTMLResponse(html)

