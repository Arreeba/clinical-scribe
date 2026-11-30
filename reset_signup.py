import sys

from app import models
from app.database import SessionLocal

email = (sys.argv[1] if len(sys.argv) > 1 else input("Email of the account to delete: ")).strip().lower()

db = SessionLocal()
doctor = db.query(models.Doctor).filter(models.Doctor.email == email).first()
if doctor is None:
    print("No account with that email.")
    sys.exit(1)

owned = db.query(models.Consultation).filter_by(doctor_id=doctor.id).count()
if owned:
    print(f"This account owns {owned} consultation(s), so it was not deleted.")
    sys.exit(1)

db.delete(doctor)
db.commit()
print("Account deleted. That registry entry can be used to sign up again.")