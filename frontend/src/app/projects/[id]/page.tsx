"use client";

import { useParams, useRouter } from "next/navigation";
import { useProject } from "@/hooks/useProjects";
import { ProjectStatusBadge } from "@/components/projects/ProjectStatusBadge";
import { Button } from "@/components/ui/Button";
import { Spinner } from "@/components/ui/Spinner";

const FEATURE_CARDS = [
  { key: "research", label: "Research" },
  { key: "google", label: "Google" },
  { key: "market", label: "Market" },
  { key: "competition", label: "Competition" },
  { key: "business", label: "Business" },
  { key: "target", label: "Target" },
  { key: "positioning", label: "Positioning" },
  { key: "keyword", label: "Keyword" },
  { key: "site", label: "Site" },
  { key: "article", label: "Article" },
  { key: "strategy", label: "Strategy" },
];

export default function ProjectDetailPage() {
  const params = useParams();
  const router = useRouter();
  const projectId = Number(params.id);

  const { data: project, isLoading, isError } = useProject(projectId);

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

  const createdAt = new Date(project.created_at).toLocaleDateString("ja-JP");
  const updatedAt = project.updated_at
    ? new Date(project.updated_at).toLocaleDateString("ja-JP")
    : null;

  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-start justify-between gap-4">
        <div className="flex flex-col gap-1">
          <button
            onClick={() => router.push("/projects")}
            className="text-sm text-gray-500 hover:text-brand-600 transition-colors text-left"
          >
            ← プロジェクト一覧
          </button>
          <h1 className="text-2xl font-bold text-gray-900">{project.name}</h1>
          <div className="flex items-center gap-3">
            <ProjectStatusBadge status={project.status} />
            <span className="text-xs text-gray-400">作成日: {createdAt}</span>
            {updatedAt && (
              <span className="text-xs text-gray-400">更新日: {updatedAt}</span>
            )}
          </div>
        </div>
        <Button variant="secondary" onClick={() => router.push(`/projects/${project.id}/edit`)}>
          編集
        </Button>
      </div>

      {project.description && (
        <div className="bg-white border border-gray-200 rounded-lg p-4">
          <p className="text-sm text-gray-600 whitespace-pre-wrap">{project.description}</p>
        </div>
      )}

      <div>
        <h2 className="text-lg font-semibold text-gray-900 mb-3">機能</h2>
        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
          {FEATURE_CARDS.map((feature) => (
            <div
              key={feature.key}
              className="bg-white border border-gray-200 rounded-lg p-4 flex flex-col gap-2"
            >
              <span className="text-sm font-medium text-gray-700">{feature.label}</span>
              <span className="text-xs text-gray-400">Coming Soon</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
