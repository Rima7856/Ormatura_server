from passlib.context import CryptContext
from starlette.concurrency import run_in_threadpool

pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")


async def hash_password(password: str) -> str:
    return await run_in_threadpool(pwd_context.hash, password)


async def verify_password(password: str, hashed_password: str) -> bool:
    return await run_in_threadpool(
        pwd_context.verify,
        password,
        hashed_password,
    )
