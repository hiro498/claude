"use client";

import { useState } from "react";
import type { Keyword, KeywordIntent, KeywordStatus } from "@/types/keyword";
import { IntentBadge, StatusBadge } from "@/components/ui/Badge";
import { Button } from "@/components/ui/Button";
import { Select } from "@/components/ui/Select";
import { Input } from "@/components/ui/Input";
import { Spinner } from "@/components/ui/Spinner";
import { useKeywords, useDeleteKeyword, useUpdateKeyword } from "@/hooks/useKeywords";

interface KeywordTableProps {
  projectId: number;
}

const INTENT_OPTIONS = [
  { value: "", label: "すべてのインテント" },
  { value: "informational", label: "情報収集" },
  { value: "navigational", label: "ナビゲーション" },
  { value: "transactional", label: "購買" },
  { value: "commercial", label: "商業的" },
  { value: "unknown", label: "不明" },
];

const STATUS_OPTIONS = [
  { value: "", label: "すべてのステータス" },
  { value: "active", label: "有効" },
  { value: "archived", label: "アーカイブ" },
  { value: "pending", label: "保留" },
];

export function KeywordTable({ projectId }: KeywordTableProps) {
  const [search, setSearch] = useState("");
  const [intent, setIntent] = useState<KeywordIntent | "">("");
  const [status, setStatus] = useState<KeywordStatus | "">("");
  const [page, setPage] = useState(1);

  const { data, isLoading, error } = useKeywords({
    project_id: projectId,
    search: search || undefined,
    intent: intent || undefined,
    status: status || undefined,
    page,
    page_size: 50,
  });

  const deleteKeyword = useDeleteKeyword();
  const updateKeyword = useUpdateKeyword();

  const handleArchive = (id: number) => {
    updateKeyword.mutate({ id, payload: { status: "archived" } });
  };

  const handleDelete = (id: number) => {
    if (window.confirm("このキーワードを削除しますか?")) {
      deleteKeyword.mutate(id);
    }
  };

  if (isLoading) {
    return (
      <div className="flex justify-center py-12">
        <Spinner size="lg" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-12 text-red-600">
        データの読み込みに失敗しました。
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap gap-3">
        <div className="flex-1 min-w-[200px]">
          <Input
            placeholder="キーワードを検索..."
            value={search}
            onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          />
        </div>
        <Select
          options={INTENT_OPTIONS}
          value={intent}
          onChange={(e) => { setIntent(e.target.value as KeywordIntent | ""); setPage(1); }}
          className="w-48"
        />
        <Select
          options={STATUS_OPTIONS}
          value={status}
          onChange={(e) => { setStatus(e.target.value as KeywordStatus | ""); setPage(1); }}
          className="w-44"
        />
      </div>

      <div className="text-sm text-gray-500">
        合計 {data?.total ?? 0} 件
      </div>

      <div className="overflow-x-auto rounded-lg border border-gray-200">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">キーワード</th>
              <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">インテント</th>
              <th className="px-4 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">検索ボリューム</th>
              <th className="px-4 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">CPC</th>
              <th className="px-4 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">難易度</th>
              <th className="px-4 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">関連度</th>
              <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">ステータス</th>
              <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-100">
            {data?.items.length === 0 && (
              <tr>
                <td colSpan={8} className="px-4 py-8 text-center text-gray-400 text-sm">
                  キーワードが見つかりません
                </td>
              </tr>
            )}
            {data?.items.map((kw: Keyword) => (
              <tr key={kw.id} className="hover:bg-gray-50 transition-colors">
                <td className="px-4 py-3">
                  <div className="text-sm font-medium text-gray-900">{kw.keyword}</div>
                  {kw.notes && (
                    <div className="text-xs text-gray-400 mt-0.5 truncate max-w-xs">{kw.notes}</div>
                  )}
                </td>
                <td className="px-4 py-3">
                  <IntentBadge intent={kw.intent} />
                </td>
                <td className="px-4 py-3 text-right text-sm text-gray-700">
                  {kw.search_volume != null ? kw.search_volume.toLocaleString() : "—"}
                </td>
                <td className="px-4 py-3 text-right text-sm text-gray-700">
                  {kw.cpc != null ? `$${kw.cpc.toFixed(2)}` : "—"}
                </td>
                <td className="px-4 py-3 text-right text-sm text-gray-700">
                  {kw.difficulty != null ? `${kw.difficulty.toFixed(0)}` : "—"}
                </td>
                <td className="px-4 py-3 text-right text-sm text-gray-700">
                  {kw.relevance_score != null
                    ? `${(kw.relevance_score * 100).toFixed(0)}%`
                    : "—"}
                </td>
                <td className="px-4 py-3">
                  <StatusBadge status={kw.status} />
                </td>
                <td className="px-4 py-3">
                  <div className="flex items-center gap-2">
                    {kw.status !== "archived" && (
                      <Button
                        size="sm"
                        variant="ghost"
                        onClick={() => handleArchive(kw.id)}
                        disabled={updateKeyword.isPending}
                      >
                        アーカイブ
                      </Button>
                    )}
                    <Button
                      size="sm"
                      variant="danger"
                      onClick={() => handleDelete(kw.id)}
                      disabled={deleteKeyword.isPending}
                    >
                      削除
                    </Button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {data && data.total_pages > 1 && (
        <div className="flex items-center justify-between pt-2">
          <Button
            variant="secondary"
            size="sm"
            onClick={() => setPage((p) => Math.max(1, p - 1))}
            disabled={page === 1}
          >
            前へ
          </Button>
          <span className="text-sm text-gray-600">
            {page} / {data.total_pages} ページ
          </span>
          <Button
            variant="secondary"
            size="sm"
            onClick={() => setPage((p) => Math.min(data.total_pages, p + 1))}
            disabled={page === data.total_pages}
          >
            次へ
          </Button>
        </div>
      )}
    </div>
  );
}
