"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { keywordGroupsApi } from "@/api/keywordGroups";
import type { KeywordGroupCreate, KeywordGroupUpdate } from "@/types/keyword";

export function useKeywordGroups(project_id: number) {
  return useQuery({
    queryKey: ["keyword-groups", project_id],
    queryFn: () => keywordGroupsApi.list(project_id),
  });
}

export function useKeywordGroup(id: number) {
  return useQuery({
    queryKey: ["keyword-groups", "detail", id],
    queryFn: () => keywordGroupsApi.getById(id),
    enabled: id > 0,
  });
}

export function useCreateKeywordGroup() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (payload: KeywordGroupCreate) => keywordGroupsApi.create(payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keyword-groups"] });
    },
  });
}

export function useUpdateKeywordGroup() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, payload }: { id: number; payload: KeywordGroupUpdate }) =>
      keywordGroupsApi.update(id, payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keyword-groups"] });
    },
  });
}

export function useDeleteKeywordGroup() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => keywordGroupsApi.delete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keyword-groups"] });
    },
  });
}

export function useAddKeywordToGroup() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ groupId, keywordId }: { groupId: number; keywordId: number }) =>
      keywordGroupsApi.addKeyword(groupId, keywordId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keyword-groups"] });
    },
  });
}

export function useRemoveKeywordFromGroup() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ groupId, keywordId }: { groupId: number; keywordId: number }) =>
      keywordGroupsApi.removeKeyword(groupId, keywordId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keyword-groups"] });
    },
  });
}
