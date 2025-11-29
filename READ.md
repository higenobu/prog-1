```markdown
# medium-pytest-example

中規模（実務的）な pytest 構成サンプルです。ユニットテスト、インテグレーション的テスト、fixture、パラメータ化、monkeypatch の例を含みます。

セットアップ
1. venv 作成（推奨）
   python3 -m venv .venv
   source .venv/bin/activate

2. 依存インストール
   pip install -r requirements.txt

テスト実行
   pytest
   pytest -k integration -m integration
   pytest tests/test_store.py::test_posts_roundtrip -q

構成
- src/app/*.py : サンプルアプリケーションコード（calc, store）
- conftest.py : 共有 fixture（db_conn, persisted_user_factory...）
- tests/ : ユニット・統合テスト

拡張案
- SQLAlchemy や Django ORM に置き換えて永続化テストを行う
- pytest-mock を使ったモック注入
- GitHub Actions ワークフローで pytest を CI 実行する
```
