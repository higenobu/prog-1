import pytest
from src.app import store

@pytest.mark.integration
def test_user_roundtrip(db_conn, persisted_user_factory):
    # persisted_user_factory は DB にユーザーを追加して返す
    u = persisted_user_factory(name="Alice DB")
    got = store.get_user(db_conn, u["id"])
    assert got is not None
    assert got["name"] == "Alice DB"
    assert got["email"] == u["email"]

@pytest.mark.integration
def test_posts_roundtrip(db_conn, persisted_user_factory, persisted_post_factory):
    u = persisted_user_factory(name="Poster")
    p1 = persisted_post_factory(user=u, title="Post 1", body="Body 1")
    p2 = persisted_post_factory(user=u, title="Post 2", body="Body 2")
    posts = store.get_posts_by_user(db_conn, u["id"])
    titles = {p["title"] for p in posts}
    assert "Post 1" in titles and "Post 2" in titles

def test_in_memory_isolation():
    # :memory: を直接使う単体テスト例（DBの isolation を確認する用途）
    import sqlite3
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON;")
    store.init_db(conn)
    uid = store.add_user(conn, "M", "m@example.com")
    assert store.get_user(conn, uid)["name"] == "M"
    conn.close()
