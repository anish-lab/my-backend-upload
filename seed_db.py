import os
import psycopg2
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).parent
ENV_PATH = BASE_DIR / ".env"

print("Loading env from:", ENV_PATH)
load_dotenv(dotenv_path=ENV_PATH)

DATABASE_URL = os.getenv("DATABASE_URL")
print("DATABASE_URL loaded as:", DATABASE_URL)

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not found in .env!")

classmates = [
    {"name":"Advaith Sriram","gender":"M","attendance":92},
    {"name":"Aishvarya M","gender":"F","attendance":87},
    {"name":"Akshatha","gender":"F","attendance":94},
    {"name":"Anish","gender":"M","attendance":96},
    {"name":"Arun Kumar","gender":"M","attendance":81},
    {"name":"Bhavana","gender":"F","attendance":89},
    {"name":"Brijesh","gender":"M","attendance":78},
    {"name":"Dhanuviyan","gender":"M","attendance":91},
    {"name":"Dhishaa","gender":"F","attendance":84},
    {"name":"Jaishreeram","gender":"M","attendance":88},
    {"name":"Janahni","gender":"F","attendance":93},
    {"name":"Jalajasri","gender":"F","attendance":85},
    {"name":"Madhumitha","gender":"F","attendance":97},
    {"name":"Mikhul","gender":"M","attendance":82},
    {"name":"Mirdhuna","gender":"F","attendance":88},
    {"name":"Miruthika","gender":"F","attendance":95},
    {"name":"Mukunthan","gender":"M","attendance":79},
    {"name":"Naveena","gender":"F","attendance":90},
    {"name":"Nithunkumar","gender":"M","attendance":83},
    {"name":"Sahana","gender":"F","attendance":92},
    {"name":"Pooja","gender":"F","attendance":77},
    {"name":"Prasharadha","gender":"F","attendance":89},
    {"name":"Prisha","gender":"F","attendance":93},
    {"name":"Aditya","gender":"M","attendance":85},
    {"name":"Rakshan","gender":"M","attendance":80},
    {"name":"Nithyasri","gender":"F","attendance":91},
    {"name":"Sakthi Dheekshanya","gender":"F","attendance":86},
    {"name":"Sakthivel","gender":"M","attendance":82},
    {"name":"Shreya","gender":"F","attendance":97},
    {"name":"Sathyaa Nandhagopal","gender":"M","attendance":76},
    {"name":"Shujjal Khan","gender":"M","attendance":88},
    {"name":"Suvekha","gender":"F","attendance":91},
    {"name":"Vinuba","gender":"F","attendance":89},
    {"name":"Vivian Jenova","gender":"F","attendance":93},
    {"name":"Yazhini A","gender":"F","attendance":94},
    {"name":"Yazhini A","gender":"F","attendance":90},
    {"name":"Advaitha","gender":"F","attendance":92},
    {"name":"Naishitha","gender":"F","attendance":86}
]

def seed_db():
    print("Connecting to DB...")
    conn = psycopg2.connect(DATABASE_URL)

    try:
        with conn:
            with conn.cursor() as cur:
                print("Clearing old data...")
                cur.execute("TRUNCATE classmates RESTART IDENTITY CASCADE")

                print("Inserting classmates...")
                insert_sql = """
                    INSERT INTO classmates (name, gender, attendance)
                    VALUES (%s, %s, %s);
                """

                for c in classmates:
                    cur.execute(insert_sql, (
                        c["name"],
                        c.get("gender"),
                        c.get("attendance", 0)
                    ))

        print(f"Seed complete: inserted {len(classmates)} rows.")

    finally:
        conn.close()
        print("DB connection closed.")

if __name__ == "__main__":
    seed_db()
