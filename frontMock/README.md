# QR Friends フロントエンド（モック）

QR Friends バックエンドAPI をテストするためのReact + TypeScript + Viteで構築されたモックフロントエンドアプリケーションです。

## 🚀 機能一覧

### ✅ 実装済み機能
- **ユーザー登録** - 新規ユーザーの作成
- **プロフィール管理** - プロフィールの作成・編集
- **QRコード表示** - 自分のプロフィール用QRコード生成
- **QRスキャン** - 他の参加者のプロフィール収集（ID入力方式）
- **スコア表示** - 個人のスコアと順位確認
- **ランキング** - 全参加者のスコアランキング
- **コレクション** - 収集したプロフィール一覧

### 🔧 技術スタック
- **フロントエンド**: React 18 + TypeScript + Vite
- **スタイリング**: CSS Custom Properties（CSS変数）
- **HTTP通信**: Axios
- **開発環境**: Vite Dev Server

## 📋 前提条件

以下がインストールされている必要があります：
- Node.js (v18以上)
- npm または yarn
- QR Friends バックエンドAPIが起動していること（http://localhost:8000）

## 🛠️ セットアップ・起動方法

### 1. 依存関係のインストール
```bash
cd frontMock
npm install
```

### 2. 開発サーバーの起動
```bash
npm run dev
```

アプリケーションが http://localhost:3000 で起動します。

### 3. バックエンドAPIの起動
別ターミナルでバックエンドAPIを起動してください：
```bash
# プロジェクトルートから
export PATH=\"$HOME/.local/bin:$PATH\"
docker-compose up -d  # MySQL起動
uv run uvicorn main:app --reload  # API起動
```

## 🎮 使い方

### 基本的な流れ
1. **ユーザー登録** - まず自分のユーザーアカウントを作成
2. **プロフィール作成** - QRコードに含まれる自分の情報を設定
3. **QRコード確認** - 自分のQRコードを確認（実際のアプリでは他の人にスキャンしてもらう）
4. **プロフィール収集** - 他の参加者のプロフィールを収集（モックではID入力）
5. **スコア確認** - 自分の成果とランキングを確認
6. **コレクション** - 集めたプロフィールを一覧表示

### テスト用データ
初期データとして以下のプロフィールが利用可能です：
- **プロフィールID: 1** - 田中太郎（開発部）
- **プロフィールID: 2** - 佐藤花子（マーケティング部）
- **プロフィールID: 3** - 鈴木一郎（営業部）

## 📁 プロジェクト構造

```
frontMock/
├── src/
│   ├── components/          # Reactコンポーネント
│   │   ├── UserRegistration.tsx    # ユーザー登録
│   │   ├── ProfileManager.tsx      # プロフィール管理
│   │   ├── QRCodeDisplay.tsx       # QRコード表示
│   │   ├── QRScanner.tsx           # QRスキャン
│   │   ├── ScoreDisplay.tsx        # スコア表示
│   │   ├── RankingDisplay.tsx      # ランキング表示
│   │   └── CollectionDisplay.tsx   # コレクション表示
│   ├── api.ts              # API通信ユーティリティ
│   ├── types.ts            # TypeScript型定義
│   ├── App.tsx             # メインアプリケーション
│   ├── main.tsx            # エントリーポイント
│   └── index.css           # スタイルシート
├── package.json
├── vite.config.ts          # Vite設定
├── tsconfig.json           # TypeScript設定
└── README.md
```

## 🔗 API エンドポイント

このフロントエンドは以下のバックエンドAPIエンドポイントを使用します：

### ユーザー管理
- `POST /users` - ユーザー作成
- `GET /users/{user_id}` - ユーザー情報取得
- `PUT /users/{user_id}` - ユーザー情報更新

### プロフィール管理  
- `POST /users/{user_id}/profile` - プロフィール作成・更新
- `GET /users/{user_id}/profile` - プロフィール取得
- `GET /profiles/{profile_id}` - 特定プロフィール取得

### プロフィール収集
- `POST /users/{user_id}/collect` - プロフィール収集
- `GET /users/{user_id}/collected` - 収集済みプロフィール一覧

### スコア・ランキング
- `GET /users/{user_id}/score` - ユーザースコア取得
- `GET /ranking` - 全ランキング取得
- `GET /ranking/top/{limit}` - 上位ランキング取得

### システム
- `GET /health` - ヘルスチェック

## 🐛 トラブルシューティング

### API接続エラー
- バックエンドAPIが起動していることを確認
- MySQL コンテナが起動していることを確認
- ポート 8000 が使用されていないか確認

### CORS エラー
- バックエンドAPIにCORS設定が必要な場合があります
- 開発環境ではViteのプロキシ設定を使用しています

### QRコード表示エラー
- QRコード生成に外部サービス（qr-server.com）を使用
- ネットワーク接続を確認してください

## 🚧 実装の制限事項

### モック機能として実装されている部分
- **QRスキャン**: 実際のカメラスキャンではなくID入力方式
- **QRコード生成**: 外部サービスを使用（実際のアプリでは内部生成を推奨）
- **認証**: 簡易的なユーザーIDベースの管理

### 本格実装時の推奨事項
- カメラアクセス機能の実装（`html5-qrcode`ライブラリなど）
- JWT認証の実装
- オフライン対応
- PWA対応
- 画像アップロード機能
- プッシュ通知

## 📝 開発用コマンド

```bash
# 開発サーバー起動
npm run dev

# ビルド
npm run build

# プレビュー（ビルド後の確認）
npm run preview

# 型チェック
npx tsc --noEmit

# リント
npm run lint
```

## 🤝 貢献

このモックアプリケーションの改善提案や追加機能の実装など、貢献を歓迎します！

## 📄 ライセンス

このモックアプリケーションはデモンストレーション目的で作成されています。