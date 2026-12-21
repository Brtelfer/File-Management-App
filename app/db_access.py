import os
import mysql.connector
import app.sql_queries as Q
import app.static.outputs as outputs
import getpass
from dotenv import load_dotenv, find_dotenv, set_key

# Initial setup and framing

FIELDS = {
    "DB_HOST":     {"label": "MySQL host",     "secret": False},
    "DB_USER":     {"label": "MySQL user",     "secret": False},
    "DB_PASSWORD": {"label": "MySQL password", "secret": True},
}

def env_path() -> str:
    return find_dotenv(usecwd=True) or ".env"

def prompt(key: str) -> str:
    meta = FIELDS[key]
    if meta["secret"]:
        return getpass.getpass(f"{meta['label']}: ")
    return input(f"{meta['label']}: ").strip()

def save(key: str, value: str) -> None:
    os.environ[key] = value
    set_key(env_path(), key, value)

def connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST") or None,
        user=os.getenv("DB_USER") or None,
        password=os.getenv("DB_PASSWORD") or None,
    )

def ensure_db_credentials() -> None:
    load_dotenv(env_path())

    while True:
        for key in FIELDS:
            if not os.getenv(key):
                save(key, prompt(key))

        try:
            conn = connect()
            conn.close()
            return
        except Exception:
            print("\nThe credentials were not correct. Please try again.\n")

            for key in FIELDS:
                save(key, prompt(key))

ensure_db_credentials()

# ---- Input ---- 
# Sources: 
# - https://www.youtube.com/watch?v=utUhTTdKiJA
# - https://www.w3schools.com/html/html_forms.asp


# ---- DIRECTORIES ----
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "static", "outputs")
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---- DATABASE ----
# Creating the DB!!!

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
)

cusror = conn.cursor()

with open("database/schema.sql", 'r') as file:
    schema_sql_code = file.read()
cusror.execute(schema_sql_code)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database="conversion_app",
    )

# Condition: if data is stored I want to run Row_Extraction_and_Update() to display it
# for HTML
def Row_Extraction_and_Update():
    db = get_db()
    cursor = db.cursor()

    cursor.execute(Q.SELECT_CONVERSION_ROWS)
    rows = cursor.fetchall()
    print(rows)

    cursor.close()
    db.close()
    return rows

# ---- Database Storage ----
def Store_Submit_Data(db_collector):
    d = db_collector
    db = get_db()
    cursor = db.cursor()

    cursor.execute(Q.INSERT_MEDIA_TYPE, (d["media_type"],))

    type_id = cursor.lastrowid

    cursor.execute(
        Q.INSERT_MEDIA,
        (type_id, d["file_name"], d["media_link"], d["date_of_creation"],
            d["notes"], d["stored_at"],),
    )

    media_id = cursor.lastrowid

    cursor.execute(
        Q.INSERT_CONVERSION,
        (media_id, d["output_path"], d["converted_at"], d["file_size_mb"]),
    )

    db.commit()
    cursor.close()
    db.close()

# Removing local files
def remove_local_file(file_name: str):
    file_path = f"app/static/outputs/{file_name}"
    if os.path.exists(file_path):
        os.remove(file_path)
        return True
    return False

