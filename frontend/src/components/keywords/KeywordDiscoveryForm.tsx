"use client";

import { useState, type FormEvent } from "react";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Select } from "@/components/ui/Select";
import { JobStatusBadge } from "@/components/ui/Badge";
import { Spinner } from "@/components/ui/Spinner";
import { useCreateDiscoveryJob, useDiscoveryJobs, useRunDiscoveryJob } from "@/hooks/useKeywordDiscovery";
import type { KeywordDiscoveryJob } from "@/types/keyword";

interface KeywordDiscoveryFormProps {
  projectId: number;
}

const LANGUAGE_OPTIONS = [
  { value: "ja", label: "日本語" },
  { value: "en", label: "English" },
];

const COUNTRY_OPTIONS = [
  { value: "JP", label: "日本" },
  { value: "US", label: "United States" },
  { value: "GB", label: "United Kingdom" },
];

export function KeywordDiscoveryForm({ projectId }: KeywordDiscoveryFormProps) {
  const [seedInput, setSeedInput] = useState("");
  const [language, setLanguage] = useState("ja");
  const [country, setCountry] = useState("JP");
  const [maxKeywords, setMaxKeywords] = useState(100);
  const [formError, setFormError] = useState("");

  const createJob = useCreateDiscoveryJob();
  const runJob = useRunDiscoveryJob();
  const { data: jobsData, isLoading: jobsLoading } = useDiscoveryJobs(projectId);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setFormError("");

    const seeds = seedInput
      .split(/[\n,]/)
      .map((s) => s.trim())
      .filter(Boolean);

    if (seeds.length === 0) {
      setFormError("シードキーワードを1つ以上入力してください");
      return;
    }

    try {
      const job = await createJob.mutateAsync({
        project_id: projectId,
        seed_keywords: seeds,
        language,
        country,
        max_keywords: maxKeywords,
      });
      await runJob.mutateAsync(job.id);
      setSeedInput("");
    } catch {
      setFormError("キーワード発見に失敗しました。もう一度お試しください。");
    }
  };

  const isRunning = createJob.isPending || runJob.isPending;

  return (
    <div className="space-y-6">
      <form onSubmit={handleSubmit} className="bg-white rounded-lg border border-gray-200 p-6 space-y-4">
        <h2 className="text-lg font-semibold text-gray-900">新しいキーワードを発見</h2>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            シードキーワード
          </label>
          <textarea
            className="w-full rounded-md border border-gray-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500 focus:border-brand-500 resize-none"
            rows={4}
            placeholder="キーワードを改行またはカンマ区切りで入力&#10;例: SEOツール, コンテンツマーケティング"
            value={seedInput}
            onChange={(e) => setSeedInput(e.target.value)}
            disabled={isRunning}
          />
        </div>

        <div className="grid grid-cols-3 gap-3">
          <Select
            label="言語"
            options={LANGUAGE_OPTIONS}
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            disabled={isRunning}
          />
          <Select
            label="国/地域"
            options={COUNTRY_OPTIONS}
            value={country}
            onChange={(e) => setCountry(e.target.value)}
            disabled={isRunning}
          />
          <div className="flex flex-col gap-1">
            <label className="text-sm font-medium text-gray-700">最大件数</label>
            <input
              type="number"
              min={10}
              max={500}
              value={maxKeywords}
              onChange={(e) => setMaxKeywords(Number(e.target.value))}
              disabled={isRunning}
              className="block w-full rounded-md border border-gray-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
            />
          </div>
        </div>

        {formError && (
          <p className="text-sm text-red-600">{formError}</p>
        )}

        <Button type="submit" loading={isRunning} className="w-full">
          {isRunning ? "AI がキーワードを発見中..." : "キーワードを発見する"}
        </Button>
      </form>

      <div className="space-y-3">
        <h3 className="text-base font-semibold text-gray-800">発見履歴</h3>
        {jobsLoading && (
          <div className="flex justify-center py-6">
            <Spinner />
          </div>
        )}
        {jobsData?.items.length === 0 && !jobsLoading && (
          <p className="text-sm text-gray-400 text-center py-6">発見ジョブがありません</p>
        )}
        <div className="space-y-2">
          {jobsData?.items.map((job: KeywordDiscoveryJob) => (
            <div
              key={job.id}
              className="bg-white rounded-lg border border-gray-200 p-4 flex items-start justify-between"
            >
              <div className="space-y-1 flex-1 min-w-0">
                <div className="flex items-center gap-2">
                  <JobStatusBadge status={job.status} />
                  <span className="text-xs text-gray-400">
                    {new Date(job.created_at).toLocaleString("ja-JP")}
                  </span>
                </div>
                <p className="text-sm text-gray-700 truncate">
                  シード: {job.seed_keywords.join(", ")}
                </p>
                {job.result_summary && (
                  <p className="text-xs text-gray-500">
                    発見数: {(job.result_summary as { total_discovered?: number }).total_discovered ?? 0} 件
                  </p>
                )}
                {job.error_message && (
                  <p className="text-xs text-red-500">{job.error_message}</p>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
