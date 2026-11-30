import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

load_dotenv()
url = make_url(os.environ["DATABASE_URL"])
NAME = "clinical_scribe"

# Connect to the server's default database, only to create ours
engine = create_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
with engine.connect() as connection:
    exists = connection.execute(
        text("SELECT 1 FROM pg_database WHERE datname = :n"), {"n": NAME}
    ).scalar()
    if exists:
        print(f'The database "{NAME}" already exists.')
    else:
        connection.execute(text(f'CREATE DATABASE "{NAME}"'))
        print(f'Created the database "{NAME}".')