"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { keywordDiscoveryApi } from "@/api/keywordDiscovery";
import type { KeywordDiscoveryJobCreate } from "@/types/keyword";

export function useDiscoveryJobs(project_id: number) {
  return useQuery({
    queryKey: ["discovery-jobs", project_id],
    queryFn: () => keywordDiscoveryApi.listJobs(project_id),
  });
}

export function useDiscoveryJob(jobId: number) {
  return useQuery({
    queryKey: ["discovery-jobs", "detail", jobId],
    queryFn: () => keywordDiscoveryApi.getJob(jobId),
    enabled: jobId > 0,
  });
}

export function useCreateDiscoveryJob() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (payload: KeywordDiscoveryJobCreate) =>
      keywordDiscoveryApi.createJob(payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["discovery-jobs"] });
    },
  });
}

export function useRunDiscoveryJob() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (jobId: number) => keywordDiscoveryApi.runJob(jobId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["discovery-jobs"] });
      queryClient.invalidateQueries({ queryKey: ["keywords"] });
    },
  });
}
