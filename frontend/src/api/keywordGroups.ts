import apiClient from "@/lib/axios";
import type {
  KeywordGroup,
  KeywordGroupCreate,
  KeywordGroupListResponse,
  KeywordGroupUpdate,
} from "@/types/keyword";

export const keywordGroupsApi = {
  list: async (project_id: number): Promise<KeywordGroupListResponse> => {
    const { data } = await apiClient.get<KeywordGroupListResponse>("/api/v1/keyword-groups", {
      params: { project_id },
    });
    return data;
  },

  getById: async (id: number): Promise<KeywordGroup> => {
    const { data } = await apiClient.get<KeywordGroup>(`/api/v1/keyword-groups/${id}`);
    return data;
  },

  create: async (payload: KeywordGroupCreate): Promise<KeywordGroup> => {
    const { data } = await apiClient.post<KeywordGroup>("/api/v1/keyword-groups", payload);
    return data;
  },

  update: async (id: number, payload: KeywordGroupUpdate): Promise<KeywordGroup> => {
    const { data } = await apiClient.patch<KeywordGroup>(`/api/v1/keyword-groups/${id}`, payload);
    return data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/api/v1/keyword-groups/${id}`);
  },

  addKeyword: async (groupId: number, keywordId: number): Promise<KeywordGroup> => {
    const { data } = await apiClient.post<KeywordGroup>(
      `/api/v1/keyword-groups/${groupId}/keywords`,
      { keyword_id: keywordId }
    );
    return data;
  },

  removeKeyword: async (groupId: number, keywordId: number): Promise<KeywordGroup> => {
    const { data } = await apiClient.delete<KeywordGroup>(
      `/api/v1/keyword-groups/${groupId}/keywords/${keywordId}`
    );
    return data;
  },
};
