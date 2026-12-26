import os

def index():
    return {"message": "Hello from the API container!"}

def hello():
    return {"message": "Hello from updated API!"}

def database_version(connect):
    conn = connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("POSTGRES_DB", "postgres"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "secret"),
        connect_timeout=5,
    )
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            return {"postgres_version": cur.fetchone()[0]}
    finally:
        conn.close()
