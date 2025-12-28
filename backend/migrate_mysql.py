"""
MySQL Database Migration Script
Adds missing columns for AI features (key_points, flashcards, quiz)
"""
import pymysql
from dotenv import load_dotenv
import os
import sys

# Set UTF-8 encoding for console output
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Load environment variables
load_dotenv()

# Get database connection details from DATABASE_URL
db_url = os.getenv("DATABASE_URL")
print(f"Database URL: {db_url}")

# Parse the MySQL connection string
# Format: mysql+pymysql://user:password@host:port/database
if db_url and "mysql" in db_url:
    # Remove the mysql+pymysql:// prefix
    connection_str = db_url.replace("mysql+pymysql://", "")
    
    # Split user:password@host:port/database
    if "@" in connection_str:
        credentials, rest = connection_str.split("@")
        username, password = credentials.split(":")
        
        if "/" in rest:
            host_port, database = rest.split("/")
            if ":" in host_port:
                host, port = host_port.split(":")
                port = int(port)
            else:
                host = host_port
                port = 3306
        else:
            host = rest
            port = 3306
            database = "lectures_db"
    else:
        print("[ERROR] Invalid DATABASE_URL format")
        exit(1)
    
    print(f"Connecting to MySQL: {host}:{port}/{database}")
    
    try:
        # Connect to MySQL
        connection = pymysql.connect(
            host=host,
            port=port,
            user=username,
            password=password,
            database=database
        )
        
        cursor = connection.cursor()
        
        print("[SUCCESS] Connected to MySQL")
        
        # Check if columns exist
        cursor.execute("""
            SELECT COLUMN_NAME 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = %s 
            AND TABLE_NAME = 'lectures'
        """, (database,))
        
        existing_columns = [row[0] for row in cursor.fetchall()]
        print(f"Existing columns: {existing_columns}")
        
        # Add missing columns
        if 'key_points' not in existing_columns:
            print("Adding 'key_points' column...")
            cursor.execute("ALTER TABLE lectures ADD COLUMN key_points JSON NULL")
            print("[OK] Added key_points column")
        else:
            print("[SKIP] key_points column already exists")
        
        if 'flashcards' not in existing_columns:
            print("Adding 'flashcards' column...")
            cursor.execute("ALTER TABLE lectures ADD COLUMN flashcards JSON NULL")
            print("[OK] Added flashcards column")
        else:
            print("[SKIP] flashcards column already exists")
        
        if 'quiz' not in existing_columns:
            print("Adding 'quiz' column...")
            cursor.execute("ALTER TABLE lectures ADD COLUMN quiz JSON NULL")
            print("[OK] Added quiz column")
        else:
            print("[SKIP] quiz column already exists")
        
        connection.commit()
        print("\n[SUCCESS] Database migration completed!")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        exit(1)
else:
    print("[ERROR] No MySQL DATABASE_URL found in .env file")
    exit(1)
