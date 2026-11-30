from app import models
from app.database import SessionLocal, engine

db = SessionLocal()
print("Database:", engine.dialect.name)

print("\nAccounts:")
for d in db.query(models.Doctor).order_by(models.Doctor.id):
    print(f"  id {d.id}  username {d.username}  email {d.email}  registry_id {d.registry_id}")

print("\nRegistry:")
for r in db.query(models.DoctorRegistry).order_by(models.DoctorRegistry.id):
    print(f"  {r.licence_number}  {r.full_name}  {r.email}  active={r.active}")