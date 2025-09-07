#!/bin/bash

# QR Friends フロントエンド起動スクリプト

echo "🚀 QR Friends フロントエンド起動スクリプト"
echo "============================================="

# Node.jsのバージョンチェック
if ! command -v node &> /dev/null; then
    echo "❌ Node.js がインストールされていません"
    echo "   Node.js v18以上をインストールしてください"
    exit 1
fi

NODE_VERSION=$(node --version | cut -d'.' -f1 | cut -d'v' -f2)
if [ $NODE_VERSION -lt 18 ]; then
    echo "⚠️  Node.js のバージョンが古いです (現在: $(node --version))"
    echo "   Node.js v18以上を推奨します"
fi

# npmのバージョンチェック
if ! command -v npm &> /dev/null; then
    echo "❌ npm がインストールされていません"
    exit 1
fi

echo "✅ Node.js: $(node --version)"
echo "✅ npm: $(npm --version)"
echo ""

# バックエンドAPIの起動確認
echo "🔍 バックエンドAPI接続確認中..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ バックエンドAPI (http://localhost:8000) に接続できました"
else
    echo "⚠️  バックエンドAPI (http://localhost:8000) に接続できません"
    echo "   以下のコマンドでバックエンドAPIを起動してください:"
    echo ""
    echo "   cd .."
    echo "   export PATH=\"\$HOME/.local/bin:\$PATH\""
    echo "   docker-compose up -d"
    echo "   uv run uvicorn main:app --reload"
    echo ""
    echo "   APIが起動してからフロントエンドを再起動してください"
    echo ""
fi

# package.jsonの存在確認
if [ ! -f "package.json" ]; then
    echo "❌ package.json が見つかりません"
    echo "   frontMock ディレクトリ内で実行してください"
    exit 1
fi

# node_modules の存在確認
if [ ! -d "node_modules" ]; then
    echo "📦 依存関係をインストール中..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ 依存関係のインストールに失敗しました"
        exit 1
    fi
    echo "✅ 依存関係のインストールが完了しました"
fi

echo ""
echo "🎯 フロントエンドを起動します..."
echo "   URL: http://localhost:3000"
echo "   終了するには Ctrl+C を押してください"
echo ""

# 開発サーバー起動
npm run dev