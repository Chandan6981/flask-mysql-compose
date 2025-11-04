import os
import time
from flask import Flask
import pymysql

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "user")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "pass")
DB_NAME = os.environ.get("DB_NAME", "appdb")
DB_PORT = int(os.environ.get("DB_PORT", 3306))

def get_db_connection(retries=10, delay=3):
    last_exc = None
    for i in range(retries):
        try:
            conn = pymysql.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                port=DB_PORT,
                cursorclass=pymysql.cursors.DictCursor,
                autocommit=True,
            )
            return conn
        except Exception as e:
            last_exc = e
            print(f"[db] connection attempt {i+1}/{retries} failed: {e}")
            time.sleep(delay)
    raise last_exc

@app.route("/")
def index():
    # connect (with retries)
    conn = get_db_connection()
    with conn.cursor() as cur:
        # create sample table if not exists
        cur.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=INNODB;
        """)
        # insert a row for counting
        cur.execute("INSERT INTO visits () VALUES ();")
        cur.execute("SELECT COUNT(*) AS cnt FROM visits;")
        row = cur.fetchone()
    conn.close()
    return f"Hello from Flask! visits count in DB = {row['cnt']}"

if __name__ == "__main__":
    # listen on all interfaces so container exposes it
    app.run(host="0.0.0.0", port=5000)
