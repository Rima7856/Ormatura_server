from src.core.logger import setup_logger
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.app.databases.create_tables import create_tables
from src.app.routers.identify import identified_router
from src.app.routers.users import users
from src.app.routers.chats import chats
from src.app.routers.support import support
from src.app.routers.auth import auth_server
from src.app.routers.messages import messages

logger = setup_logger()

create_tables()

app = FastAPI(title="Messenger API")


app.include_router(identified_router.router)
app.include_router(auth_server.router)
app.include_router(users.router)
app.include_router(messages.router)
app.include_router(chats.router)
app.include_router(support.router)


origins = [
    "https://ormatura.ru",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info("Server starting...")

# if __name__ == "__main__":
#     import uvicorn
#     logger.info("Server starting...")
#     uvicorn.run(
#         "server.app.main:app",
#         host="0.0.0.0",
#         # port=8000,
#         # reload=True
#     )
