import apiClient from "@/lib/axios";
import type {
  Keyword,
  KeywordCreate,
  KeywordListResponse,
  KeywordUpdate,
} from "@/types/keyword";

export interface ListKeywordsParams {
  project_id: number;
  status?: string;
  intent?: string;
  search?: string;
  page?: number;
  page_size?: number;
}

export const keywordsApi = {
  list: async (params: ListKeywordsParams): Promise<KeywordListResponse> => {
    const { data } = await apiClient.get<KeywordListResponse>("/api/v1/keywords", { params });
    return data;
  },

  getById: async (id: number): Promise<Keyword> => {
    const { data } = await apiClient.get<Keyword>(`/api/v1/keywords/${id}`);
    return data;
  },

  create: async (payload: KeywordCreate): Promise<Keyword> => {
    const { data } = await apiClient.post<Keyword>("/api/v1/keywords", payload);
    return data;
  },

  update: async (id: number, payload: KeywordUpdate): Promise<Keyword> => {
    const { data } = await apiClient.patch<Keyword>(`/api/v1/keywords/${id}`, payload);
    return data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/api/v1/keywords/${id}`);
  },
};
