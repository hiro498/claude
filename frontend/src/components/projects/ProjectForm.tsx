"use client";

import { useState } from "react";
import type { Project, ProjectCreate, ProjectStatus, ProjectUpdate } from "@/types/project";
import { Input } from "@/components/ui/Input";
import { Select } from "@/components/ui/Select";
import { Button } from "@/components/ui/Button";

interface ProjectFormProps {
  initialData?: Project;
  onSubmit: (data: ProjectCreate | ProjectUpdate) => Promise<void>;
  onCancel: () => void;
  submitLabel?: string;
}

const STATUS_OPTIONS = [
  { value: "DRAFT", label: "下書き" },
  { value: "ACTIVE", label: "進行中" },
  { value: "ARCHIVED", label: "アーカイブ" },
];

interface FormErrors {
  name?: string;
}

export function ProjectForm({ initialData, onSubmit, onCancel, submitLabel = "保存" }: ProjectFormProps) {
  const [name, setName] = useState(initialData?.name ?? "");
  const [description, setDescription] = useState(initialData?.description ?? "");
  const [status, setStatus] = useState<ProjectStatus>(initialData?.status ?? "DRAFT");
  const [errors, setErrors] = useState<FormErrors>({});
  const [submitting, setSubmitting] = useState(false);

  function validate(): boolean {
    const newErrors: FormErrors = {};
    if (!name.trim()) {
      newErrors.name = "プロジェクト名は必須です";
    } else if (name.trim().length > 255) {
      newErrors.name = "プロジェクト名は255文字以内で入力してください";
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!validate()) return;
    setSubmitting(true);
    try {
      await onSubmit({
        name: name.trim(),
        description: description.trim() || null,
        status,
      });
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="flex flex-col gap-4">
      <Input
        label="プロジェクト名"
        value={name}
        onChange={(e) => setName(e.target.value)}
        error={errors.name}
        placeholder="例: Hydra SEO戦略 2024"
        maxLength={255}
      />

      <div className="flex flex-col gap-1">
        <label className="text-sm font-medium text-gray-700">説明</label>
        <textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          rows={3}
          className="block w-full rounded-md border border-gray-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500 focus:border-brand-500 placeholder:text-gray-400 resize-none"
          placeholder="プロジェクトの概要を入力してください（任意）"
        />
      </div>

      <Select
        label="ステータス"
        value={status}
        onChange={(e) => setStatus(e.target.value as ProjectStatus)}
        options={STATUS_OPTIONS}
      />

      <div className="flex items-center justify-end gap-3 pt-2">
        <Button type="button" variant="secondary" onClick={onCancel} disabled={submitting}>
          キャンセル
        </Button>
        <Button type="submit" loading={submitting}>
          {submitLabel}
        </Button>
      </div>
    </form>
  );
}
