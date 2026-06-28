"use client";

import { useState } from "react";
import type { KeywordGroup } from "@/types/keyword";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Modal } from "@/components/ui/Modal";
import { Spinner } from "@/components/ui/Spinner";
import { KeywordGroupCard } from "@/components/keywords/KeywordGroupCard";
import {
  useKeywordGroups,
  useCreateKeywordGroup,
  useUpdateKeywordGroup,
} from "@/hooks/useKeywordGroups";

interface KeywordGroupManagerProps {
  projectId: number;
}

export function KeywordGroupManager({ projectId }: KeywordGroupManagerProps) {
  const [modalOpen, setModalOpen] = useState(false);
  const [editingGroup, setEditingGroup] = useState<KeywordGroup | null>(null);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [formError, setFormError] = useState("");

  const { data, isLoading } = useKeywordGroups(projectId);
  const createGroup = useCreateKeywordGroup();
  const updateGroup = useUpdateKeywordGroup();

  const openCreate = () => {
    setEditingGroup(null);
    setName("");
    setDescription("");
    setFormError("");
    setModalOpen(true);
  };

  const openEdit = (group: KeywordGroup) => {
    setEditingGroup(group);
    setName(group.name);
    setDescription(group.description ?? "");
    setFormError("");
    setModalOpen(true);
  };

  const handleSubmit = async () => {
    setFormError("");
    if (!name.trim()) {
      setFormError("グループ名を入力してください");
      return;
    }

    try {
      if (editingGroup) {
        await updateGroup.mutateAsync({
          id: editingGroup.id,
          payload: { name: name.trim(), description: description.trim() || null },
        });
      } else {
        await createGroup.mutateAsync({
          name: name.trim(),
          description: description.trim() || null,
          project_id: projectId,
        });
      }
      setModalOpen(false);
    } catch {
      setFormError("保存に失敗しました。もう一度お試しください。");
    }
  };

  const isSaving = createGroup.isPending || updateGroup.isPending;

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-semibold text-gray-900">キーワードグループ</h2>
        <Button onClick={openCreate}>新規グループ作成</Button>
      </div>

      {isLoading && (
        <div className="flex justify-center py-10">
          <Spinner size="lg" />
        </div>
      )}

      {!isLoading && data?.items.length === 0 && (
        <div className="text-center py-10 text-gray-400">
          <p className="text-sm">グループがまだありません</p>
          <p className="text-xs mt-1">「新規グループ作成」からグループを作成してください</p>
        </div>
      )}

      <div className="space-y-3">
        {data?.items.map((group: KeywordGroup) => (
          <KeywordGroupCard key={group.id} group={group} onEdit={openEdit} />
        ))}
      </div>

      <Modal
        open={modalOpen}
        onClose={() => setModalOpen(false)}
        title={editingGroup ? "グループを編集" : "新規グループ作成"}
      >
        <div className="space-y-4">
          <Input
            label="グループ名"
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="例: 購買インテント キーワード"
            disabled={isSaving}
          />
          <div className="flex flex-col gap-1">
            <label className="text-sm font-medium text-gray-700">説明（任意）</label>
            <textarea
              className="w-full rounded-md border border-gray-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500 resize-none"
              rows={3}
              placeholder="このグループの説明..."
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              disabled={isSaving}
            />
          </div>
          {formError && <p className="text-sm text-red-600">{formError}</p>}
          <div className="flex justify-end gap-3 pt-2">
            <Button variant="secondary" onClick={() => setModalOpen(false)} disabled={isSaving}>
              キャンセル
            </Button>
            <Button onClick={handleSubmit} loading={isSaving}>
              {editingGroup ? "更新" : "作成"}
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  );
}
