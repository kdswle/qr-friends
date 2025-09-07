-- QR Friends データベース初期化SQL

-- ユーザーテーブル
CREATE TABLE IF NOT EXISTS users (
    id VARCHAR(255) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    department VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- プロフィールテーブル
CREATE TABLE IF NOT EXISTS profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL,
    department VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    hobby TEXT,
    qr_code_data JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- スコアテーブル
CREATE TABLE IF NOT EXISTS user_scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL,
    total_score INT DEFAULT 0,
    profiles_collected INT DEFAULT 0,
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_score (user_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- 収集されたプロフィールテーブル（多対多の関係）
CREATE TABLE IF NOT EXISTS collected_profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    collector_user_id VARCHAR(255) NOT NULL,
    collected_profile_id INT NOT NULL,
    collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    points_earned INT DEFAULT 1,
    UNIQUE KEY unique_collection (collector_user_id, collected_profile_id),
    FOREIGN KEY (collector_user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (collected_profile_id) REFERENCES profiles(id) ON DELETE CASCADE
);

-- ランキングビュー
CREATE OR REPLACE VIEW ranking_view AS
SELECT 
    ROW_NUMBER() OVER (ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC) as rank_number,
    u.id as user_id,
    u.name,
    u.department,
    us.total_score,
    us.profiles_collected,
    us.last_updated
FROM users u
JOIN user_scores us ON u.id = us.user_id
ORDER BY us.total_score DESC, us.profiles_collected DESC, u.created_at ASC;

-- インデックス作成
CREATE INDEX idx_user_scores_total_score ON user_scores(total_score);
CREATE INDEX idx_collected_profiles_collector ON collected_profiles(collector_user_id);
CREATE INDEX idx_collected_profiles_collected ON collected_profiles(collected_profile_id);
CREATE INDEX idx_profiles_user_id ON profiles(user_id);

-- サンプルデータ（開発用）
INSERT INTO users (id, name, department) VALUES 
('user1', '田中太郎', '開発部'),
('user2', '佐藤花子', 'マーケティング部'),
('user3', '鈴木一郎', '営業部')
ON DUPLICATE KEY UPDATE name=VALUES(name), department=VALUES(department);

INSERT INTO profiles (user_id, department, name, hobby, qr_code_data) VALUES 
('user1', '開発部', '田中太郎', 'プログラミング、読書', JSON_OBJECT('user_id', 'user1', 'department', '開発部', 'name', '田中太郎', 'hobby', 'プログラミング、読書')),
('user2', 'マーケティング部', '佐藤花子', '映画鑑賞、料理', JSON_OBJECT('user_id', 'user2', 'department', 'マーケティング部', 'name', '佐藤花子', 'hobby', '映画鑑賞、料理')),
('user3', '営業部', '鈴木一郎', 'ゴルフ、釣り', JSON_OBJECT('user_id', 'user3', 'department', '営業部', 'name', '鈴木一郎', 'hobby', 'ゴルフ、釣り'))
ON DUPLICATE KEY UPDATE 
    department=VALUES(department), 
    name=VALUES(name), 
    hobby=VALUES(hobby), 
    qr_code_data=VALUES(qr_code_data);

INSERT INTO user_scores (user_id, total_score, profiles_collected) VALUES 
('user1', 0, 0),
('user2', 0, 0),
('user3', 0, 0)
ON DUPLICATE KEY UPDATE 
    total_score=VALUES(total_score), 
    profiles_collected=VALUES(profiles_collected);