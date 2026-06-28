"use client";

import { useParams, useRouter } from "next/navigation";
import { useProject, useUpdateProject } from "@/hooks/useProjects";
import { ProjectForm } from "@/components/projects/ProjectForm";
import { Spinner } from "@/components/ui/Spinner";
import type { ProjectUpdate } from "@/types/project";

export default function EditProjectPage() {
  const params = useParams();
  const router = useRouter();
  const projectId = Number(params.id);

  const { data: project, isLoading, isError } = useProject(projectId);
  const updateMutation = useUpdateProject(projectId);

  async function handleSubmit(data: ProjectUpdate) {
    await updateMutation.mutateAsync(data);
    router.push(`/projects/${projectId}`);
  }

  if (isLoading) {
    return (
      <div className="flex justify-center py-12">
        <Spinner />
      </div>
    );
  }

  if (isError || !project) {
    return <div className="text-center py-12 text-red-600">プロジェクトが見つかりません</div>;
  }

  return (
    <div className="max-w-lg mx-auto flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">プロジェクト編集</h1>
        <p className="text-sm text-gray-500 mt-1">{project.name}</p>
      </div>

      <div className="bg-white border border-gray-200 rounded-lg p-6">
        <ProjectForm
          initialData={project}
          onSubmit={handleSubmit}
          onCancel={() => router.push(`/projects/${projectId}`)}
          submitLabel="更新"
        />
      </div>
    </div>
  );
}
