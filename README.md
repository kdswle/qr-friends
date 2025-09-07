# 🎉 QR Friends

QRコードを使った忘年会向けプロフィール交流ゲームアプリケーション

## 📖 概要

QR Friendsは、社員同士の交流を促進するレクリエーションアプリです。参加者がプロフィールを共有し、QRコードを通じて他の参加者のプロフィールを収集するゲーム形式のアプリケーションです。

詳細は[Project_Summary.md](Project_Summary.md)をご確認ください。

## 🏗️ システム構成

このリポジトリには以下が含まれています：

### バックエンドAPI
- **場所**: プロジェクトルート
- **技術**: Python + FastAPI + MySQL
- **機能**: ユーザー管理、プロフィール管理、スコア集計、ランキング

### フロントエンド（モック）
- **場所**: `frontMock/` ディレクトリ  
- **技術**: React + TypeScript + Vite
- **機能**: API動作確認用のWebアプリケーション

## 🚀 クイックスタート

### 1. バックエンドAPI起動

```bash
# MySQL起動
docker-compose up -d

# Python環境セットアップ（初回のみ）
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv sync

# APIサーバー起動
uv run uvicorn main:app --reload
```

APIは http://localhost:8000 で起動します。

### 2. フロントエンド起動（オプション）

```bash
cd frontMock
npm install
npm run dev
```

フロントエンドは http://localhost:3000 で起動します。

## 🛠️ 技術スタック

### バックエンド
- **Python**: 3.12+ (uv管理)
- **FastAPI**: RESTful API
- **MySQL**: データベース (Docker)
- **SQLAlchemy**: ORM
- **Pydantic**: バリデーション

### フロントエンド
- **React**: 18
- **TypeScript**: 型安全性
- **Vite**: 高速ビルド
- **Axios**: HTTP通信

## 📁 プロジェクト構造

```
qr-friends/
├── main.py                 # APIエントリーポイント
├── routers/                # APIエンドポイント
│   ├── users.py           # ユーザー管理
│   ├── profiles.py        # プロフィール管理
│   └── scores.py          # スコア・ランキング
├── models.py              # データベースモデル
├── schemas.py             # Pydanticスキーマ
├── database.py            # DB接続
├── docker-compose.yml     # MySQL + phpMyAdmin
├── init.sql               # DB初期化
├── CLAUDE.md              # 開発設定
├── api_design.md          # API仕様書
└── frontMock/             # フロントエンドモック
    ├── src/
    ├── package.json
    └── README.md
```

## 🌟 主要機能

### ✅ 実装済み
- **ユーザー登録・管理**
- **プロフィール作成・編集**
- **QRコード用データ生成** 
- **プロフィール収集（QRスキャン）**
- **スコア計算・更新**
- **リアルタイムランキング**
- **収集プロフィール一覧**

### 🔗 API エンドポイント
- `POST /users` - ユーザー作成
- `GET /users/{user_id}/profile` - プロフィール取得
- `POST /users/{user_id}/collect` - プロフィール収集
- `GET /ranking` - ランキング取得
- など11個のエンドポイント（詳細は[api_design.md](api_design.md)）

## 🎮 使用方法

1. **ユーザー登録**: 参加者の基本情報を登録
2. **プロフィール作成**: QRコードに含める情報を設定  
3. **QRコード表示**: 自分のプロフィール用QRコードを表示
4. **プロフィール収集**: 他の参加者のQRコードをスキャン
5. **スコア確認**: 収集成果とランキングを確認

## 📊 データベース

### 利用可能ツール
- **phpMyAdmin**: http://localhost:8080
- **直接接続**: localhost:3306 (qrfriends/password)

### テーブル構成
- `users` - ユーザー基本情報
- `profiles` - プロフィール（QRコード用）
- `user_scores` - スコア集計
- `collected_profiles` - 収集記録
- `ranking_view` - ランキング用ビュー

## 🔧 開発

### 開発コマンド
```bash
# API開発サーバー起動
uv run uvicorn main:app --reload

# フロントエンド開発サーバー起動  
cd frontMock && npm run dev

# データベースリセット
docker-compose down -v && docker-compose up -d
```

### ドキュメント
- **API仕様**: http://localhost:8000/docs (Swagger)
- **開発設定**: [CLAUDE.md](CLAUDE.md)
- **フロントエンド**: [frontMock/README.md](frontMock/README.md)

