import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url

load_dotenv()
url = make_url(os.environ["DATABASE_URL"])

# Connect to the server's default database, only to look at the list
engine = create_engine(url.set(database="postgres"))
with engine.connect() as connection:
    print("Connected as:", connection.execute(text("SELECT current_user")).scalar())
    rows = connection.execute(text(
        "SELECT d.datname, r.rolname FROM pg_database d "
        "JOIN pg_roles r ON r.oid = d.datdba "
        "WHERE d.datistemplate = false ORDER BY d.datname"
    )).all()
    print("\nDatabases on this server (name, owner):")
    for name, owner in rows:
        print(f"  {name}   owner: {owner}")