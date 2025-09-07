import { useState } from 'react';
import { userApi } from '../api';

interface UserRegistrationProps {
  onUserCreated: (userId: string) => void;
}

function UserRegistration({ onUserCreated }: UserRegistrationProps) {
  const [formData, setFormData] = useState({
    id: '',
    name: '',
    department: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>('');
  const [success, setSuccess] = useState<string>('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!formData.id || !formData.name || !formData.department) {
      setError('すべてのフィールドを入力してください');
      return;
    }

    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const user = await userApi.create(formData);
      setSuccess(`ユーザー「${user.name}」を作成しました！`);
      onUserCreated(user.id);
    } catch (err: any) {
      if (err.response?.status === 409) {
        setError('このユーザーIDは既に使用されています');
      } else {
        setError('ユーザー作成に失敗しました');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData(prev => ({
      ...prev,
      [e.target.name]: e.target.value
    }));
  };

  return (
    <div className=\"card\">
      <h2>👤 ユーザー登録</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '20px' }}>
        QR Friendsに参加するためのユーザー情報を入力してください
      </p>

      {error && <div className=\"error\">{error}</div>}
      {success && <div className=\"success\">{success}</div>}

      <form onSubmit={handleSubmit}>
        <div className=\"form-group\">
          <label htmlFor=\"id\">ユーザーID *</label>
          <input
            type=\"text\"
            id=\"id\"
            name=\"id\"
            className=\"form-input\"
            value={formData.id}
            onChange={handleChange}
            placeholder=\"例: user001\"
            disabled={loading}
          />
        </div>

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

        <button 
          type=\"submit\" 
          className=\"btn btn-primary\" 
          disabled={loading}
          style={{ width: '100%' }}
        >
          {loading ? '作成中...' : 'ユーザー登録'}
        </button>
      </form>
    </div>
  );
}

export default UserRegistration;