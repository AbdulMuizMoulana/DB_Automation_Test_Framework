from pathlib import Path


def read_sql_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"SQL file not found: {path}")
    return p.read_text(encoding="utf-8")


def fetch_one(db, query: str, params=None):
    with db.cursor() as cur:
        cur.execute(query, params)
        return cur.fetchone()


def fetch_all(db, query: str, params=None):
    with db.cursor() as cur:
        cur.execute(query, params)
        return cur.fetchall()


def execute(db, query: str, params=None):
    with db.cursor() as cur:
        cur.execute(query, params)
