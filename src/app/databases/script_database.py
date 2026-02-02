from sqlalchemy import text
from src.app.databases.database import engine

with engine.connect() as conn:
    conn.execute(
        text("ALTER TABLE users ADD COLUMN avatar_url TEXT")
    )
    conn.commit()
