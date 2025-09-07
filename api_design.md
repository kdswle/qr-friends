# QR Friends API 設計仕様

## 概要
QR Friendsアプリケーション用のRESTful APIの設計仕様書

## データモデル

### User (ユーザー)
```json
{
  "id": "string",
  "name": "string",
  "department": "string",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Profile (プロフィール)
```json
{
  "id": "integer",
  "user_id": "string",
  "department": "string", 
  "name": "string",
  "hobby": "string",
  "qr_code_data": "object",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### UserScore (ユーザースコア)
```json
{
  "user_id": "string",
  "total_score": "integer",
  "profiles_collected": "integer",
  "last_updated": "datetime"
}
```

### CollectedProfile (収集プロフィール)
```json
{
  "collector_user_id": "string",
  "collected_profile_id": "integer", 
  "collected_at": "datetime",
  "points_earned": "integer"
}
```

## API エンドポイント

### 1. ユーザー管理

#### POST /users - 新規ユーザー作成
**Request:**
```json
{
  "id": "user123",
  "name": "田中太郎",
  "department": "開発部"
}
```
**Response (201):**
```json
{
  "id": "user123",
  "name": "田中太郎", 
  "department": "開発部",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### GET /users/{user_id} - ユーザー情報取得
**Response (200):**
```json
{
  "id": "user123",
  "name": "田中太郎",
  "department": "開発部", 
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### PUT /users/{user_id} - ユーザー情報更新
**Request:**
```json
{
  "name": "田中次郎",
  "department": "設計部"
}
```
**Response (200):**
```json
{
  "id": "user123",
  "name": "田中次郎",
  "department": "設計部",
  "created_at": "2023-12-01T10:00:00Z", 
  "updated_at": "2023-12-01T11:00:00Z"
}
```

### 2. プロフィール管理

#### POST /users/{user_id}/profile - プロフィール作成・更新
**Request:**
```json
{
  "department": "開発部",
  "name": "田中太郎",
  "hobby": "プログラミング、読書"
}
```
**Response (201):**
```json
{
  "id": 1,
  "user_id": "user123",
  "department": "開発部",
  "name": "田中太郎",
  "hobby": "プログラミング、読書",
  "qr_code_data": {
    "user_id": "user123",
    "department": "開発部", 
    "name": "田中太郎",
    "hobby": "プログラミング、読書"
  },
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### GET /users/{user_id}/profile - プロフィール取得
**Response (200):**
```json
{
  "id": 1,
  "user_id": "user123",
  "department": "開発部",
  "name": "田中太郎", 
  "hobby": "プログラミング、読書",
  "qr_code_data": {
    "user_id": "user123",
    "department": "開発部",
    "name": "田中太郎", 
    "hobby": "プログラミング、読書"
  },
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### GET /profiles/{profile_id} - 特定プロフィール取得
**Response (200):**
```json
{
  "id": 1,
  "user_id": "user123",
  "department": "開発部",
  "name": "田中太郎",
  "hobby": "プログラミング、読書",
  "qr_code_data": {
    "user_id": "user123",
    "department": "開発部",
    "name": "田中太郎",
    "hobby": "プログラミング、読書"
  }
}
```

### 3. プロフィール収集

#### POST /users/{user_id}/collect - プロフィール収集
**Request:**
```json
{
  "profile_id": 2
}
```
**Response (201):**
```json
{
  "message": "Profile collected successfully",
  "points_earned": 1,
  "total_score": 5,
  "collected_profile": {
    "id": 2,
    "name": "佐藤花子",
    "department": "マーケティング部",
    "hobby": "映画鑑賞、料理"
  }
}
```

#### GET /users/{user_id}/collected - 収集プロフィール一覧
**Response (200):**
```json
{
  "total_collected": 2,
  "total_score": 5,
  "profiles": [
    {
      "id": 2,
      "name": "佐藤花子",
      "department": "マーケティング部", 
      "hobby": "映画鑑賞、料理",
      "collected_at": "2023-12-01T11:00:00Z",
      "points_earned": 1
    },
    {
      "id": 3,
      "name": "鈴木一郎",
      "department": "営業部",
      "hobby": "ゴルフ、釣り",
      "collected_at": "2023-12-01T12:00:00Z",
      "points_earned": 1
    }
  ]
}
```

### 4. スコア・ランキング

#### GET /users/{user_id}/score - ユーザースコア取得
**Response (200):**
```json
{
  "user_id": "user123",
  "total_score": 5,
  "profiles_collected": 2,
  "rank": 3,
  "last_updated": "2023-12-01T12:00:00Z"
}
```

#### GET /ranking - 全ランキング取得
**Response (200):**
```json
{
  "ranking": [
    {
      "rank": 1,
      "user_id": "user456",
      "name": "佐藤花子",
      "department": "マーケティング部",
      "total_score": 10,
      "profiles_collected": 5
    },
    {
      "rank": 2,
      "user_id": "user789",
      "name": "鈴木一郎", 
      "department": "営業部",
      "total_score": 8,
      "profiles_collected": 4
    }
  ]
}
```

#### GET /ranking/top/{limit} - 上位ランキング取得
**Response (200):**
```json
{
  "limit": 3,
  "ranking": [
    {
      "rank": 1,
      "user_id": "user456",
      "name": "佐藤花子",
      "department": "マーケティング部",
      "total_score": 10,
      "profiles_collected": 5
    }
  ]
}
```

### 5. システム

#### GET /health - ヘルスチェック
**Response (200):**
```json
{
  "status": "healthy",
  "timestamp": "2023-12-01T10:00:00Z",
  "database": "connected"
}
```

## エラーレスポンス

### 400 Bad Request
```json
{
  "error": "Bad Request",
  "message": "Invalid request data",
  "details": ["name is required", "department must be a string"]
}
```

### 404 Not Found
```json
{
  "error": "Not Found", 
  "message": "User not found"
}
```

### 409 Conflict
```json
{
  "error": "Conflict",
  "message": "Profile already collected"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```