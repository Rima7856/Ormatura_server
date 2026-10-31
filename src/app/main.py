from src.core.logger import setup_logger
from fastapi import FastAPI
from contextlib import asynccontextmanager
from starlette.middleware.cors import CORSMiddleware
import httpx
from src.app.databases.create_tables import create_tables

from src.app.routers.identify import identified_router
from src.app.routers.users.users import users_router
from src.app.routers.chats.chats import chats_router
from src.app.routers.support import support
from src.app.routers.auth.auth import auth_router
from src.app.routers.messages.messages import messages_router
from src.app.routers.settings.settings import settings_router
from src.app.routers.none.none import none_router
from src.app.routers.download.files import files_router
logger = setup_logger()

create_tables()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    app.state.http_client = httpx.AsyncClient(timeout=10)
    yield
    # shutdown
    await app.state.http_client.aclose()


app = FastAPI(title="Ormatura API", lifespan=lifespan)


app.include_router(identified_router.router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(messages_router)
app.include_router(chats_router)
app.include_router(support.router)
app.include_router(settings_router)
app.include_router(none_router)
app.include_router(files_router)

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
