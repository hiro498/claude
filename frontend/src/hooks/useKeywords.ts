"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { keywordsApi, type ListKeywordsParams } from "@/api/keywords";
import type { KeywordCreate, KeywordUpdate } from "@/types/keyword";

export function useKeywords(params: ListKeywordsParams) {
  return useQuery({
    queryKey: ["keywords", params],
    queryFn: () => keywordsApi.list(params),
  });
}

export function useKeyword(id: number) {
  return useQuery({
    queryKey: ["keywords", id],
    queryFn: () => keywordsApi.getById(id),
    enabled: id > 0,
  });
}

export function useCreateKeyword() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (payload: KeywordCreate) => keywordsApi.create(payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keywords"] });
    },
  });
}

export function useUpdateKeyword() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, payload }: { id: number; payload: KeywordUpdate }) =>
      keywordsApi.update(id, payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keywords"] });
    },
  });
}

export function useDeleteKeyword() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => keywordsApi.delete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["keywords"] });
    },
  });
}
