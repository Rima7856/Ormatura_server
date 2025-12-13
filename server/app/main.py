# app/main.py
from fastapi import FastAPI
from databases.create_tables import create_tables
from server.app.routers import users, auth_server, chats, identified_router, support
from server.app.routers.messages import messages

create_tables()

app = FastAPI(title="Messenger API")


app.include_router(identified_router.router)
app.include_router(auth_server.router)
app.include_router(users.router)
app.include_router(messages.router)
app.include_router(chats.router)
app.include_router(support.router)

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(
#         "server.app.main:app",
#         host="0.0.0.0",
#         # port=8000,
#         # reload=True
#     )
