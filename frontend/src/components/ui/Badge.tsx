import { clsx } from "clsx";
import type { KeywordIntent, KeywordStatus, JobStatus } from "@/types/keyword";

type BadgeVariant = "gray" | "blue" | "green" | "yellow" | "red" | "purple" | "indigo";

interface BadgeProps {
  children: React.ReactNode;
  variant?: BadgeVariant;
  className?: string;
}

const variantClasses: Record<BadgeVariant, string> = {
  gray: "bg-gray-100 text-gray-800",
  blue: "bg-blue-100 text-blue-800",
  green: "bg-green-100 text-green-800",
  yellow: "bg-yellow-100 text-yellow-800",
  red: "bg-red-100 text-red-800",
  purple: "bg-purple-100 text-purple-800",
  indigo: "bg-indigo-100 text-indigo-800",
};

export function Badge({ children, variant = "gray", className }: BadgeProps) {
  return (
    <span
      className={clsx(
        "inline-flex items-center px-2 py-0.5 rounded text-xs font-medium",
        variantClasses[variant],
        className
      )}
    >
      {children}
    </span>
  );
}

const intentVariantMap: Record<KeywordIntent, BadgeVariant> = {
  informational: "blue",
  navigational: "gray",
  transactional: "green",
  commercial: "purple",
  unknown: "gray",
};

const intentLabelMap: Record<KeywordIntent, string> = {
  informational: "情報収集",
  navigational: "ナビゲーション",
  transactional: "購買",
  commercial: "商業的",
  unknown: "不明",
};

export function IntentBadge({ intent }: { intent: KeywordIntent }) {
  return (
    <Badge variant={intentVariantMap[intent]}>{intentLabelMap[intent]}</Badge>
  );
}

const statusVariantMap: Record<KeywordStatus, BadgeVariant> = {
  active: "green",
  archived: "gray",
  pending: "yellow",
};

const statusLabelMap: Record<KeywordStatus, string> = {
  active: "有効",
  archived: "アーカイブ",
  pending: "保留",
};

export function StatusBadge({ status }: { status: KeywordStatus }) {
  return (
    <Badge variant={statusVariantMap[status]}>{statusLabelMap[status]}</Badge>
  );
}

const jobStatusVariantMap: Record<JobStatus, BadgeVariant> = {
  pending: "yellow",
  running: "blue",
  completed: "green",
  failed: "red",
};

const jobStatusLabelMap: Record<JobStatus, string> = {
  pending: "待機中",
  running: "実行中",
  completed: "完了",
  failed: "失敗",
};

export function JobStatusBadge({ status }: { status: JobStatus }) {
  return (
    <Badge variant={jobStatusVariantMap[status]}>{jobStatusLabelMap[status]}</Badge>
  );
}
