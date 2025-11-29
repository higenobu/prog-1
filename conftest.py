# プロジェクト共通の pytest fixtures（ファクトリ、DB、一時ファイルなど）
import itertools
import sqlite3
from typing import Callable, Dict
import pytest
from pathlib import Path

from src.app import store

def _make_counter():
    return itertools.count(1)

@pytest.fixture(scope="session")
def project_root(tmp_path_factory):
    # テスト実行セッションにつき一度だけ作られるルート（必要なら拡張可能）
    p = tmp_path_factory.mktemp("project")
    return p

@pytest.fixture
def user_factory() -> Callable[..., Dict]:
    """
    インメモリ用の user dict factory（DB を使わない単体テスト用）
    テストごとに id が 1,2,... とリセットされる（function scope）
    """
    counter = _make_counter()
    def _user(**overrides):
        i = next(counter)
        data = {"id": i, "name": overrides.get("name", f"User {i}"), "email": overrides.get("email", f"user{i}@example.com")}
        data.update(overrides)
        return data
    return _user

@pytest.fixture
def db_path(tmp_path):
    """
    インテグレーション的テスト向け：一時的な SQLite ファイル DB のパスを返す
    """
    return str(tmp_path / "test.db")

@pytest.fixture
def db_conn(db_path):
    """
    DB 接続を返す fixture。テストごとにファイル DB に接続し schema を初期化する。
    必要に応じて :memory: に切り替え可能。
    """
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    store.init_db(conn)
    yield conn
    try:
        conn.close()
    except Exception:
        pass

@pytest.fixture
def persisted_user_factory(db_conn) -> Callable[..., Dict]:
    """
    DB にユーザーを挿入して返すファクトリ
    """
    counter = _make_counter()
    def _puser(**overrides):
        i = next(counter)
        name = overrides.get("name", f"DBUser {i}")
        email = overrides.get("email", f"dbuser{i}@example.com")
        uid = store.add_user(db_conn, name, email)
        data = {"id": uid, "name": name, "email": email}
        data.update(overrides)
        return data
    return _puser

@pytest.fixture
def persisted_post_factory(db_conn, persisted_user_factory) -> Callable[..., Dict]:
    """
    DB に post を挿入して返すファクトリ
    """
    counter = _make_counter()
    def _ppost(user=None, **overrides):
        i = next(counter)
        if user is None:
            user = persisted_user_factory()
        title = overrides.get("title", f"Post {i}")
        body = overrides.get("body", "")
        pid = store.add_post(db_conn, user["id"], title, body)
        data = {"id": pid, "title": title, "body": body, "user": user}
        data.update(overrides)
        return data
    return _ppost
