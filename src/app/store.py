# シンプルな SQLite ベースのストア（ファイル or :memory: に接続して使う）
import sqlite3
from typing import List, Dict

_SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    body TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""

def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(_SCHEMA)
    conn.commit()

def add_user(conn: sqlite3.Connection, name: str, email: str) -> int:
    cur = conn.execute("INSERT INTO users(name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    return cur.lastrowid

def get_user(conn: sqlite3.Connection, user_id: int) -> Dict:
    cur = conn.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    row = cur.fetchone()
    return {"id": row[0], "name": row[1], "email": row[2]} if row else None

def add_post(conn: sqlite3.Connection, user_id: int, title: str, body: str = "") -> int:
    cur = conn.execute("INSERT INTO posts(user_id, title, body) VALUES (?, ?, ?)", (user_id, title, body))
    conn.commit()
    return cur.lastrowid

def get_posts_by_user(conn: sqlite3.Connection, user_id: int) -> List[Dict]:
    cur = conn.execute("SELECT id, title, body FROM posts WHERE user_id = ?", (user_id,))
    return [{"id": r[0], "title": r[1], "body": r[2]} for r in cur.fetchall()]
