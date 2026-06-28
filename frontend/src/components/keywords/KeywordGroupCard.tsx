"use client";

import { useState } from "react";
import type { KeywordGroup } from "@/types/keyword";
import { Button } from "@/components/ui/Button";
import { IntentBadge } from "@/components/ui/Badge";
import { useDeleteKeywordGroup, useRemoveKeywordFromGroup } from "@/hooks/useKeywordGroups";

interface KeywordGroupCardProps {
  group: KeywordGroup;
  onEdit: (group: KeywordGroup) => void;
}

export function KeywordGroupCard({ group, onEdit }: KeywordGroupCardProps) {
  const [expanded, setExpanded] = useState(false);
  const deleteGroup = useDeleteKeywordGroup();
  const removeKeyword = useRemoveKeywordFromGroup();

  const handleDelete = () => {
    if (window.confirm(`グループ「${group.name}」を削除しますか?`)) {
      deleteGroup.mutate(group.id);
    }
  };

  const handleRemoveKeyword = (keywordId: number) => {
    removeKeyword.mutate({ groupId: group.id, keywordId });
  };

  return (
    <div className="bg-white rounded-lg border border-gray-200 overflow-hidden">
      <div className="p-4 flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <h3 className="font-semibold text-gray-900 text-sm">{group.name}</h3>
          {group.description && (
            <p className="text-xs text-gray-500 mt-0.5">{group.description}</p>
          )}
          <p className="text-xs text-gray-400 mt-1">
            {group.items.length} キーワード
          </p>
        </div>
        <div className="flex items-center gap-2 ml-4 shrink-0">
          <Button size="sm" variant="secondary" onClick={() => setExpanded((e) => !e)}>
            {expanded ? "閉じる" : "展開"}
          </Button>
          <Button size="sm" variant="ghost" onClick={() => onEdit(group)}>
            編集
          </Button>
          <Button
            size="sm"
            variant="danger"
            onClick={handleDelete}
            disabled={deleteGroup.isPending}
          >
            削除
          </Button>
        </div>
      </div>

      {expanded && (
        <div className="border-t border-gray-100">
          {group.items.length === 0 ? (
            <p className="text-center text-sm text-gray-400 py-4">キーワードがありません</p>
          ) : (
            <table className="min-w-full divide-y divide-gray-50">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-4 py-2 text-left text-xs font-medium text-gray-500">キーワード</th>
                  <th className="px-4 py-2 text-left text-xs font-medium text-gray-500">インテント</th>
                  <th className="px-4 py-2 text-right text-xs font-medium text-gray-500">検索Vol</th>
                  <th className="px-4 py-2 text-left text-xs font-medium text-gray-500">操作</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-50">
                {group.items.map((item) => (
                  <tr key={item.id} className="hover:bg-gray-50">
                    <td className="px-4 py-2 text-sm text-gray-900">{item.keyword.keyword}</td>
                    <td className="px-4 py-2">
                      <IntentBadge intent={item.keyword.intent} />
                    </td>
                    <td className="px-4 py-2 text-right text-sm text-gray-600">
                      {item.keyword.search_volume != null
                        ? item.keyword.search_volume.toLocaleString()
                        : "—"}
                    </td>
                    <td className="px-4 py-2">
                      <Button
                        size="sm"
                        variant="ghost"
                        onClick={() => handleRemoveKeyword(item.keyword_id)}
                        disabled={removeKeyword.isPending}
                      >
                        削除
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}
    </div>
  );
}
