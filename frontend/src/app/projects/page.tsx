"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import type { Project, ProjectStatus } from "@/types/project";
import { useProjects, useDeleteProject } from "@/hooks/useProjects";
import { ProjectCard } from "@/components/projects/ProjectCard";
import { Button } from "@/components/ui/Button";
import { Select } from "@/components/ui/Select";
import { Input } from "@/components/ui/Input";
import { Spinner } from "@/components/ui/Spinner";

const STATUS_FILTER_OPTIONS = [
  { value: "", label: "すべて" },
  { value: "DRAFT", label: "下書き" },
  { value: "ACTIVE", label: "進行中" },
  { value: "ARCHIVED", label: "アーカイブ" },
];

export default function ProjectsPage() {
  const router = useRouter();
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState<ProjectStatus | "">("");
  const [page, setPage] = useState(1);
  const [deleteTarget, setDeleteTarget] = useState<Project | null>(null);

  const { data, isLoading, isError } = useProjects({
    search: search || undefined,
    status: (status as ProjectStatus) || undefined,
    page,
    page_size: 12,
  });

  const deleteMutation = useDeleteProject();

  async function handleDelete(project: Project) {
    setDeleteTarget(project);
  }

  async function confirmDelete() {
    if (!deleteTarget) return;
    await deleteMutation.mutateAsync(deleteTarget.id);
    setDeleteTarget(null);
  }

  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-gray-900">プロジェクト</h1>
        <Button onClick={() => router.push("/projects/new")}>+ 新規プロジェクト</Button>
      </div>

      <div className="flex items-center gap-3">
        <div className="flex-1 max-w-xs">
          <Input
            placeholder="プロジェクト名で検索"
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setPage(1);
            }}
          />
        </div>
        <div className="w-40">
          <Select
            options={STATUS_FILTER_OPTIONS}
            value={status}
            onChange={(e) => {
              setStatus(e.target.value as ProjectStatus | "");
              setPage(1);
            }}
            placeholder=""
          />
        </div>
      </div>

      {isLoading && (
        <div className="flex justify-center py-12">
          <Spinner />
        </div>
      )}

      {isError && (
        <div className="text-center py-12 text-red-600">データの取得に失敗しました。</div>
      )}

      {data && data.items.length === 0 && (
        <div className="text-center py-12 text-gray-500">
          <p className="text-lg mb-2">プロジェクトがありません</p>
          <p className="text-sm">「+ 新規プロジェクト」から作成してください</p>
        </div>
      )}

      {data && data.items.length > 0 && (
        <>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {data.items.map((project) => (
              <ProjectCard
                key={project.id}
                project={project}
                onView={(p) => router.push(`/projects/${p.id}`)}
                onEdit={(p) => router.push(`/projects/${p.id}/edit`)}
                onDelete={handleDelete}
              />
            ))}
          </div>

          {data.total_pages > 1 && (
            <div className="flex items-center justify-center gap-2">
              <Button
                variant="secondary"
                size="sm"
                disabled={page === 1}
                onClick={() => setPage((p) => p - 1)}
              >
                前へ
              </Button>
              <span className="text-sm text-gray-600">
                {page} / {data.total_pages}
              </span>
              <Button
                variant="secondary"
                size="sm"
                disabled={page === data.total_pages}
                onClick={() => setPage((p) => p + 1)}
              >
                次へ
              </Button>
            </div>
          )}
        </>
      )}

      {deleteTarget && (
        <div className="fixed inset-0 bg-black/40 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg shadow-lg p-6 max-w-sm w-full mx-4">
            <h2 className="text-lg font-semibold text-gray-900 mb-2">削除の確認</h2>
            <p className="text-sm text-gray-600 mb-4">
              「{deleteTarget.name}」を削除しますか？この操作は元に戻せません。
            </p>
            <div className="flex justify-end gap-3">
              <Button variant="secondary" onClick={() => setDeleteTarget(null)}>
                キャンセル
              </Button>
              <Button
                variant="danger"
                loading={deleteMutation.isPending}
                onClick={confirmDelete}
              >
                削除
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
