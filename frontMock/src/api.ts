import axios from 'axios';
import type { 
  User, 
  Profile, 
  UserScore, 
  RankingEntry, 
  CollectedProfilesResponse,
  ProfileCollectResponse 
} from './types';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// User API
export const userApi = {
  create: async (userData: { id: string; name: string; department: string }): Promise<User> => {
    const response = await api.post('/users', userData);
    return response.data;
  },
  
  get: async (userId: string): Promise<User> => {
    const response = await api.get(`/users/${userId}`);
    return response.data;
  },
  
  update: async (userId: string, userData: { name?: string; department?: string }): Promise<User> => {
    const response = await api.put(`/users/${userId}`, userData);
    return response.data;
  },
};

// Profile API
export const profileApi = {
  create: async (userId: string, profileData: { department: string; name: string; hobby?: string }): Promise<Profile> => {
    const response = await api.post(`/users/${userId}/profile`, profileData);
    return response.data;
  },
  
  get: async (userId: string): Promise<Profile> => {
    const response = await api.get(`/users/${userId}/profile`);
    return response.data;
  },
  
  getById: async (profileId: number): Promise<Profile> => {
    const response = await api.get(`/profiles/${profileId}`);
    return response.data;
  },
  
  collect: async (userId: string, profileId: number): Promise<ProfileCollectResponse> => {
    const response = await api.post(`/users/${userId}/collect`, { profile_id: profileId });
    return response.data;
  },
  
  getCollected: async (userId: string): Promise<CollectedProfilesResponse> => {
    const response = await api.get(`/users/${userId}/collected`);
    return response.data;
  },
};

// Score API
export const scoreApi = {
  get: async (userId: string): Promise<UserScore> => {
    const response = await api.get(`/users/${userId}/score`);
    return response.data;
  },
  
  getRanking: async (): Promise<{ ranking: RankingEntry[] }> => {
    const response = await api.get('/ranking');
    return response.data;
  },
  
  getTopRanking: async (limit: number): Promise<{ limit: number; ranking: RankingEntry[] }> => {
    const response = await api.get(`/ranking/top/${limit}`);
    return response.data;
  },
};

// Health Check
export const healthApi = {
  check: async (): Promise<{ status: string; timestamp: string; database: string }> => {
    const response = await api.get('/health');
    return response.data;
  },
};