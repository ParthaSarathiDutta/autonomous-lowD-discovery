"""
Very small SQLite wrapper using SQLAlchemy for results.
"""
from sqlalchemy import create_engine, text
import json, os

DDL = """
CREATE TABLE IF NOT EXISTS candidates (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  data TEXT
);
"""

def connect(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    eng = create_engine(f"sqlite:///{path}")
    with eng.begin() as cx:
        cx.execute(text(DDL))
    return eng

def insert_candidate(eng, obj: dict):
    with eng.begin() as cx:
        cx.execute(text("INSERT INTO candidates (data) VALUES (:d)"), {"d": json.dumps(obj)})

def fetch_all(eng):
    with eng.begin() as cx:
        rows = cx.execute(text("SELECT id, data FROM candidates")).fetchall()
    out = []
    for i, d in rows:
        out.append({"id": i, **json.loads(d)})
    return out
