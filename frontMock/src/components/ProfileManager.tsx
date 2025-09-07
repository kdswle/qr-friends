import { useState, useEffect } from 'react';
import { profileApi } from '../api';
import type { Profile } from '../types';

interface ProfileManagerProps {
  userId: string;
}

function ProfileManager({ userId }: ProfileManagerProps) {
  const [profile, setProfile] = useState<Profile | null>(null);
  const [formData, setFormData] = useState({
    department: '',
    name: '',
    hobby: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>('');
  const [success, setSuccess] = useState<string>('');

  useEffect(() => {
    loadProfile();
  }, [userId]);

  const loadProfile = async () => {
    try {
      const existingProfile = await profileApi.get(userId);
      setProfile(existingProfile);
      setFormData({
        department: existingProfile.department,
        name: existingProfile.name,
        hobby: existingProfile.hobby || '',
      });
    } catch (err: any) {
      if (err.response?.status !== 404) {
        setError('プロフィール読み込みに失敗しました');
      }
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!formData.name || !formData.department) {
      setError('名前と部署は必須です');
      return;
    }

    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const updatedProfile = await profileApi.create(userId, formData);
      setProfile(updatedProfile);
      setSuccess('プロフィールを更新しました！');
    } catch (err: any) {
      setError('プロフィール更新に失敗しました');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    setFormData(prev => ({
      ...prev,
      [e.target.name]: e.target.value
    }));
  };

  return (
    <div className=\"card\">
      <h2>📝 プロフィール作成・編集</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '20px' }}>
        QRコードに含まれるプロフィール情報を設定してください
      </p>

      {error && <div className=\"error\">{error}</div>}
      {success && <div className=\"success\">{success}</div>}

      <form onSubmit={handleSubmit}>
        <div className=\"form-group\">
          <label htmlFor=\"name\">お名前 *</label>
          <input
            type=\"text\"
            id=\"name\"
            name=\"name\"
            className=\"form-input\"
            value={formData.name}
            onChange={handleChange}
            placeholder=\"例: 田中太郎\"
            disabled={loading}
          />
        </div>

        <div className=\"form-group\">
          <label htmlFor=\"department\">部署 *</label>
          <select
            id=\"department\"
            name=\"department\"
            className=\"form-input\"
            value={formData.department}
            onChange={handleChange}
            disabled={loading}
          >
            <option value=\"\">選択してください</option>
            <option value=\"開発部\">開発部</option>
            <option value=\"営業部\">営業部</option>
            <option value=\"マーケティング部\">マーケティング部</option>
            <option value=\"人事部\">人事部</option>
            <option value=\"総務部\">総務部</option>
            <option value=\"経理部\">経理部</option>
            <option value=\"企画部\">企画部</option>
            <option value=\"デザイン部\">デザイン部</option>
            <option value=\"その他\">その他</option>
          </select>
        </div>

        <div className=\"form-group\">
          <label htmlFor=\"hobby\">趣味・興味</label>
          <textarea
            id=\"hobby\"
            name=\"hobby\"
            className=\"form-input\"
            value={formData.hobby}
            onChange={handleChange}
            placeholder=\"例: プログラミング、映画鑑賞、料理\"
            rows={3}
            disabled={loading}
          />
        </div>

        <button 
          type=\"submit\" 
          className=\"btn btn-primary\" 
          disabled={loading}
          style={{ width: '100%' }}
        >
          {loading ? '更新中...' : 'プロフィール更新'}
        </button>
      </form>

      {profile && (
        <div style={{ marginTop: '30px', padding: '20px', backgroundColor: '#f8fafc', borderRadius: '8px' }}>
          <h3>現在のプロフィール</h3>
          <p><strong>ID:</strong> {profile.id}</p>
          <p><strong>名前:</strong> {profile.name}</p>
          <p><strong>部署:</strong> {profile.department}</p>
          <p><strong>趣味:</strong> {profile.hobby || '未設定'}</p>
          <p><strong>作成日:</strong> {profile.created_at ? new Date(profile.created_at).toLocaleString('ja-JP') : '-'}</p>
        </div>
      )}
    </div>
  );
}

export default ProfileManager;