export type KeywordIntent =
  | "informational"
  | "navigational"
  | "transactional"
  | "commercial"
  | "unknown";

export type KeywordStatus = "active" | "archived" | "pending";

export type JobStatus = "pending" | "running" | "completed" | "failed";

export interface Keyword {
  id: number;
  keyword: string;
  search_volume: number | null;
  cpc: number | null;
  competition: number | null;
  difficulty: number | null;
  relevance_score: number | null;
  intent: KeywordIntent;
  source: string | null;
  notes: string | null;
  status: KeywordStatus;
  project_id: number;
  discovery_job_id: number | null;
  created_at: string;
  updated_at: string | null;
}

export interface KeywordListResponse {
  items: Keyword[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface KeywordCreate {
  keyword: string;
  project_id: number;
  search_volume?: number | null;
  cpc?: number | null;
  competition?: number | null;
  difficulty?: number | null;
  relevance_score?: number | null;
  intent?: KeywordIntent;
  source?: string | null;
  notes?: string | null;
  status?: KeywordStatus;
  discovery_job_id?: number | null;
}

export interface KeywordUpdate {
  keyword?: string;
  search_volume?: number | null;
  cpc?: number | null;
  competition?: number | null;
  difficulty?: number | null;
  relevance_score?: number | null;
  intent?: KeywordIntent;
  source?: string | null;
  notes?: string | null;
  status?: KeywordStatus;
}

export interface KeywordGroupItem {
  id: number;
  keyword_group_id: number;
  keyword_id: number;
  keyword: Keyword;
  created_at: string;
}

export interface KeywordGroup {
  id: number;
  name: string;
  description: string | null;
  project_id: number;
  items: KeywordGroupItem[];
  created_at: string;
  updated_at: string | null;
}

export interface KeywordGroupListResponse {
  items: KeywordGroup[];
  total: number;
}

export interface KeywordGroupCreate {
  name: string;
  description?: string | null;
  project_id: number;
}

export interface KeywordGroupUpdate {
  name?: string;
  description?: string | null;
}

export interface KeywordDiscoveryJob {
  id: number;
  project_id: number;
  seed_keywords: string[];
  language: string;
  country: string;
  max_keywords: number;
  status: JobStatus;
  error_message: string | null;
  result_summary: Record<string, unknown> | null;
  created_at: string;
  started_at: string | null;
  completed_at: string | null;
}

export interface KeywordDiscoveryJobDetail extends KeywordDiscoveryJob {
  keywords: Keyword[];
}

export interface KeywordDiscoveryJobListResponse {
  items: KeywordDiscoveryJob[];
  total: number;
}

export interface KeywordDiscoveryJobCreate {
  project_id: number;
  seed_keywords: string[];
  language?: string;
  country?: string;
  max_keywords?: number;
}
