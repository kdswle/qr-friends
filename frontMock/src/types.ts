export interface User {
  id: string;
  name: string;
  department: string;
  created_at?: string;
  updated_at?: string;
}

export interface Profile {
  id: number;
  user_id: string;
  department: string;
  name: string;
  hobby?: string;
  qr_code_data?: any;
  created_at?: string;
  updated_at?: string;
}

export interface UserScore {
  user_id: string;
  total_score: number;
  profiles_collected: number;
  rank?: number;
  last_updated?: string;
}

export interface RankingEntry {
  rank: number;
  user_id: string;
  name: string;
  department: string;
  total_score: number;
  profiles_collected: number;
}

export interface CollectedProfile {
  id: number;
  name: string;
  department: string;
  hobby?: string;
  collected_at: string;
  points_earned: number;
}

export interface CollectedProfilesResponse {
  total_collected: number;
  total_score: number;
  profiles: CollectedProfile[];
}

export interface ProfileCollectResponse {
  message: string;
  points_earned: number;
  total_score: number;
  collected_profile: Profile;
}