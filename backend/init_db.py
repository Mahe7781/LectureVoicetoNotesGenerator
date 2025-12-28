import sys
from dotenv import load_dotenv

# Force load .env
load_dotenv()

# Import Database stuff
from app.database import engine, Base

# Import Models explicitly to ensure they are registered
from app.models import user_model, lecture_model

print("Initializing Database...")
print(f"Detected Models: {Base.metadata.tables.keys()}")

try:
    Base.metadata.create_all(bind=engine)
    print("[SUCCESS] All tables created successfully!")
except Exception as e:
    print(f"[ERROR] Failed to create tables: {e}")
    sys.exit(1)
