# QR Friends バックエンド開発設定

## プロジェクト概要
QR Friends のバックエンドAPIサーバー。社員がプロフィールを共有し、QRコードを通じて他の社員のプロフィールを収集するゲーム形式のアプリケーションです。

## 技術スタック
- **Python**: 3.12+
- **パッケージ管理**: uv
- **Webフレームワーク**: FastAPI
- **ASGIサーバー**: Uvicorn
- **バリデーション**: Pydantic
- **データベース**: MySQL 8.0
- **ORM**: SQLAlchemy
- **データベースドライバー**: PyMySQL

## 環境構築

### 前提条件
- Python 3.12以上
- uv (Python パッケージマネージャー)
- Docker & Docker Compose

### セットアップ
```bash
# uvのインストール (未インストールの場合)
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"

# MySQLコンテナの起動
docker-compose up -d

# 依存関係のインストール
uv sync

# 開発サーバーの起動
uv run python main.py
# または
uv run uvicorn main:app --reload
```

## API仕様

### エンドポイント
- `GET /` - API情報
- `GET /health` - ヘルスチェック
- `POST /users/{user_id}/score` - ユーザースコア更新
- `GET /users/{user_id}/score` - ユーザースコア取得
- `GET /ranking` - ランキング取得

### データモデル
- **UserProfile**: 部署、名前、趣味
- **UserScore**: ユーザーID、スコア、収集したプロフィール一覧
- **RankingEntry**: 順位、ユーザーID、名前、スコア

## 開発コマンド
```bash
# 開発サーバー起動
uv run uvicorn main:app --reload --port 8000

# 型チェック (future)
uv run mypy main.py

# テスト実行 (future)
uv run pytest
```

## ポート
- 開発サーバー: 8000
- APIドキュメント: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- MySQL: 3306
- phpMyAdmin: 8080

## データベース

### 接続情報
- ホスト: localhost
- ポート: 3306
- データベース名: qrfriends
- ユーザー: qrfriends
- パスワード: password

### 管理ツール
- phpMyAdmin: http://localhost:8080

### テーブル構成
- **users**: ユーザー基本情報
- **profiles**: ユーザープロフィール（QRコード用）
- **user_scores**: ユーザースコア集計
- **collected_profiles**: 収集されたプロフィール記録
- **ranking_view**: ランキング表示用ビュー

### Docker Compose コマンド
```bash
# コンテナ起動
docker-compose up -d

# ログ確認
docker-compose logs mysql

# コンテナ停止
docker-compose down

# データも削除
docker-compose down -v
```