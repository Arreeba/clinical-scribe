from sqlalchemy import inspect, text

from app.database import engine

LIMIT = 5      # rows shown per table
WIDTH = 28     # characters shown per value

inspector = inspect(engine)
print("Database:", engine.dialect.name)

with engine.connect() as connection:
    for table in sorted(inspector.get_table_names()):
        count = connection.execute(text(f'SELECT COUNT(*) FROM "{table}"')).scalar()
        print(f"\n== {table}  ({count} rows)")
        columns = [c["name"] for c in inspector.get_columns(table)]
        print("   columns:", ", ".join(columns))
        rows = connection.execute(
            text(f'SELECT * FROM "{table}" ORDER BY 1 DESC LIMIT {LIMIT}')
        ).all()
        for row in rows:
            print("   ", [str(v)[:WIDTH] for v in row])