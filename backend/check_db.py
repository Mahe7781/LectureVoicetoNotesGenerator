import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load .env from current directory
load_dotenv()

dashboard_url = os.getenv("DATABASE_URL")

print("-" * 50)
print("DATABASE CONNECTION DIAGNOSTIC")
print("-" * 50)

if not dashboard_url:
    print("[ERROR] DATABASE_URL is not set in .env file!")
    print("Please ensure backend/.env exists and has DATABASE_URL set.")
    sys.exit(1)

print(f"[INFO] Connecting to: {dashboard_url}")

try:
    # Create engine
    engine = create_engine(dashboard_url)
    
    # Try actual connection
    print("[INFO] Attempting connection...")
    with engine.connect() as connection:
        print("[SUCCESS] Connection established!")
        
        # Test query
        result = connection.execute(text("SELECT 1"))
        print(f"[SUCCESS] Test Query returned: {result.fetchone()[0]}")
        print("-" * 50)
        print("Your Database configuration is CORRECT.")
        print("-" * 50)

except Exception as e:
    print("-" * 50)
    print("[FAIL] Connection Failed!")
    print(f"Error Message: {e}")
    print("-" * 50)
    print("Troubleshooting Tips:")
    print("1. Check if MySQL is running on the port specified in URL.")
    print("2. Check if username/password are correct.")
    print("3. Check if the database name exists.")
    sys.exit(1)
