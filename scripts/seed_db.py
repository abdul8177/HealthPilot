# scripts/seed_db.py
from datetime import datetime, timedelta
from app.db.session import SessionLocal
from app.db.models import GlucoseLog

def seed_glucose_logs():
    db = SessionLocal()
    logs = [
        GlucoseLog(user_id="123", timestamp=datetime.now() - timedelta(days=1), glucose_level=180, meal_type="dinner"),
        GlucoseLog(user_id="123", timestamp=datetime.now() - timedelta(days=2), glucose_level=160, meal_type="lunch"),
        GlucoseLog(user_id="123", timestamp=datetime.now() - timedelta(days=3), glucose_level=145, meal_type="breakfast"),
    ]
    db.add_all(logs)
    db.commit()
    db.close()
    print("✅ Seeded glucose logs successfully.")

if __name__ == "__main__":
    seed_glucose_logs()
