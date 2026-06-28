import apiClient from "@/lib/axios";
import type {
  KeywordDiscoveryJob,
  KeywordDiscoveryJobCreate,
  KeywordDiscoveryJobDetail,
  KeywordDiscoveryJobListResponse,
} from "@/types/keyword";

export const keywordDiscoveryApi = {
  createJob: async (payload: KeywordDiscoveryJobCreate): Promise<KeywordDiscoveryJob> => {
    const { data } = await apiClient.post<KeywordDiscoveryJob>(
      "/api/v1/keyword-discovery/jobs",
      payload
    );
    return data;
  },

  runJob: async (jobId: number): Promise<KeywordDiscoveryJobDetail> => {
    const { data } = await apiClient.post<KeywordDiscoveryJobDetail>(
      `/api/v1/keyword-discovery/jobs/${jobId}/run`
    );
    return data;
  },

  listJobs: async (project_id: number): Promise<KeywordDiscoveryJobListResponse> => {
    const { data } = await apiClient.get<KeywordDiscoveryJobListResponse>(
      "/api/v1/keyword-discovery/jobs",
      { params: { project_id } }
    );
    return data;
  },

  getJob: async (jobId: number): Promise<KeywordDiscoveryJobDetail> => {
    const { data } = await apiClient.get<KeywordDiscoveryJobDetail>(
      `/api/v1/keyword-discovery/jobs/${jobId}`
    );
    return data;
  },
};
