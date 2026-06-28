import apiClient from "@/lib/axios";
import type { Project, ProjectCreate, ProjectListResponse, ProjectStatus, ProjectUpdate } from "@/types/project";

export interface ListProjectsParams {
  status?: ProjectStatus;
  search?: string;
  page?: number;
  page_size?: number;
}

export async function listProjects(params: ListProjectsParams = {}): Promise<ProjectListResponse> {
  const { data } = await apiClient.get<ProjectListResponse>("/api/v1/projects", { params });
  return data;
}

export async function getProject(id: number): Promise<Project> {
  const { data } = await apiClient.get<Project>(`/api/v1/projects/${id}`);
  return data;
}

export async function createProject(payload: ProjectCreate): Promise<Project> {
  const { data } = await apiClient.post<Project>("/api/v1/projects", payload);
  return data;
}

export async function updateProject(id: number, payload: ProjectUpdate): Promise<Project> {
  const { data } = await apiClient.put<Project>(`/api/v1/projects/${id}`, payload);
  return data;
}

export async function deleteProject(id: number): Promise<void> {
  await apiClient.delete(`/api/v1/projects/${id}`);
}
