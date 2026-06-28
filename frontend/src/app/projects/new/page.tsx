"use client";

import { useRouter } from "next/navigation";
import { useCreateProject } from "@/hooks/useProjects";
import { ProjectForm } from "@/components/projects/ProjectForm";
import type { ProjectCreate } from "@/types/project";

export default function NewProjectPage() {
  const router = useRouter();
  const createMutation = useCreateProject();

  async function handleSubmit(data: ProjectCreate) {
    const project = await createMutation.mutateAsync(data);
    router.push(`/projects/${project.id}`);
  }

  return (
    <div className="max-w-lg mx-auto flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">新規プロジェクト</h1>
        <p className="text-sm text-gray-500 mt-1">プロジェクトの基本情報を入力してください</p>
      </div>

      <div className="bg-white border border-gray-200 rounded-lg p-6">
        <ProjectForm
          onSubmit={handleSubmit}
          onCancel={() => router.push("/projects")}
          submitLabel="作成"
        />
      </div>
    </div>
  );
}
