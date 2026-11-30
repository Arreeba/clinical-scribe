import os
import importlib.util
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv(override=True)

# The database address comes only from the .env file. There is no fallback to a local file.
DATABASE_URL = os.environ.get("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not set. Add it to the .env file, for example: "
        "postgresql+psycopg2://USER:PASSWORD@HOST:5432/DATABASE_NAME"
    )

# Some providers write "postgres://", which SQLAlchemy no longer accepts
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Use whichever PostgreSQL driver is installed on this machine
if DATABASE_URL.startswith("postgresql://"):
    driver = "psycopg2" if importlib.util.find_spec("psycopg2") else "psycopg"
    DATABASE_URL = DATABASE_URL.replace("postgresql://", f"postgresql+{driver}://", 1)
if not DATABASE_URL.startswith("postgresql"):
    raise RuntimeError("DATABASE_URL must be a PostgreSQL address (it should start with postgresql).")

# pool_pre_ping checks that a connection is alive before using it.
# The timezone setting makes the server store every time in UTC.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"options": "-c timezone=utc"},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
