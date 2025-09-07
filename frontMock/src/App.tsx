import { useState, useEffect } from 'react';
import { healthApi } from './api';
import UserRegistration from './components/UserRegistration';
import ProfileManager from './components/ProfileManager';
import QRCodeDisplay from './components/QRCodeDisplay';
import QRScanner from './components/QRScanner';
import ScoreDisplay from './components/ScoreDisplay';
import RankingDisplay from './components/RankingDisplay';
import CollectionDisplay from './components/CollectionDisplay';

type TabType = 'register' | 'profile' | 'qr-display' | 'qr-scan' | 'score' | 'ranking' | 'collection';

function App() {
  const [activeTab, setActiveTab] = useState<TabType>('register');
  const [currentUser, setCurrentUser] = useState<string>('');
  const [isHealthy, setIsHealthy] = useState<boolean | null>(null);

  useEffect(() => {
    // Check API health on startup
    const checkHealth = async () => {
      try {
        const health = await healthApi.check();
        setIsHealthy(health.status === 'healthy' && health.database === 'connected');
      } catch (error) {
        setIsHealthy(false);
      }
    };
    checkHealth();
  }, []);

  const tabs = [
    { id: 'register' as TabType, label: 'ユーザー登録' },
    { id: 'profile' as TabType, label: 'プロフィール作成' },
    { id: 'qr-display' as TabType, label: 'QRコード表示' },
    { id: 'qr-scan' as TabType, label: 'QRスキャン' },
    { id: 'score' as TabType, label: 'スコア' },
    { id: 'ranking' as TabType, label: 'ランキング' },
    { id: 'collection' as TabType, label: 'コレクション' },
  ];

  const renderTabContent = () => {
    switch (activeTab) {
      case 'register':
        return <UserRegistration onUserCreated={setCurrentUser} />;
      case 'profile':
        return currentUser ? <ProfileManager userId={currentUser} /> : <div>まずユーザー登録をしてください</div>;
      case 'qr-display':
        return currentUser ? <QRCodeDisplay userId={currentUser} /> : <div>まずユーザー登録をしてください</div>;
      case 'qr-scan':
        return currentUser ? <QRScanner userId={currentUser} /> : <div>まずユーザー登録をしてください</div>;
      case 'score':
        return currentUser ? <ScoreDisplay userId={currentUser} /> : <div>まずユーザー登録をしてください</div>;
      case 'ranking':
        return <RankingDisplay />;
      case 'collection':
        return currentUser ? <CollectionDisplay userId={currentUser} /> : <div>まずユーザー登録をしてください</div>;
      default:
        return <div>タブを選択してください</div>;
    }
  };

  return (
    <div className=\"container\">
      <div className=\"header\">
        <h1>🎉 QR Friends</h1>
        <p>忘年会プロフィール交流アプリ - モックフロントエンド</p>
        {isHealthy !== null && (
          <div style={{ marginTop: '10px' }}>
            <span 
              style={{ 
                color: isHealthy ? '#10b981' : '#ef4444',
                fontSize: '14px',
                fontWeight: '500'
              }}
            >
              API状態: {isHealthy ? '✅ 接続OK' : '❌ 接続エラー'}
            </span>
          </div>
        )}
      </div>

      {currentUser && (
        <div className=\"card\" style={{ marginBottom: '20px', textAlign: 'center' }}>
          <strong>現在のユーザー:</strong> {currentUser}
          <button 
            onClick={() => {
              setCurrentUser('');
              setActiveTab('register');
            }}
            style={{ marginLeft: '10px', padding: '4px 8px', fontSize: '12px' }}
            className=\"btn btn-secondary\"
          >
            ユーザー変更
          </button>
        </div>
      )}

      <nav className=\"nav-tabs\">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            className={`nav-tab ${activeTab === tab.id ? 'active' : ''}`}
            onClick={() => setActiveTab(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </nav>

      <div className=\"tab-content\">
        {renderTabContent()}
      </div>
    </div>
  );
}

export default App;