from sqlalchemy import func

from app import models
from app.database import SessionLocal, engine

db = SessionLocal()
print("Database:", engine.dialect.name, engine.url.host, engine.url.database)

name = input("Full name: ").strip()
email = input("Google email: ").strip().lower()
specialty = input("Specialty (press Enter for Dermatology): ").strip() or "Dermatology"

if not name or "@" not in email:
    raise SystemExit("A name and a valid email are required. Nothing was added.")
if db.query(models.DoctorRegistry).filter(func.lower(models.DoctorRegistry.email) == email).first():
    raise SystemExit("That email is already in the registry. Nothing was added.")

numbers = []
for (existing,) in db.query(models.DoctorRegistry.licence_number):
    tail = existing.split("-")[-1]
    if tail.isdigit():
        numbers.append(int(tail))
licence = f"DERM-{(max(numbers) if numbers else 0) + 1:04d}"

db.add(models.DoctorRegistry(full_name=name, email=email, specialty=specialty,
                             licence_number=licence, active=True))
db.commit()
print(f"Added {name} with licence number {licence}.")