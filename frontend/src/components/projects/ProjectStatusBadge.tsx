import { clsx } from "clsx";
import type { ProjectStatus } from "@/types/project";

interface ProjectStatusBadgeProps {
  status: ProjectStatus;
  className?: string;
}

const statusConfig: Record<ProjectStatus, { label: string; className: string }> = {
  DRAFT: {
    label: "下書き",
    className: "bg-gray-100 text-gray-700",
  },
  ACTIVE: {
    label: "進行中",
    className: "bg-green-100 text-green-700",
  },
  ARCHIVED: {
    label: "アーカイブ",
    className: "bg-yellow-100 text-yellow-700",
  },
};

export function ProjectStatusBadge({ status, className }: ProjectStatusBadgeProps) {
  const config = statusConfig[status];
  return (
    <span
      className={clsx(
        "inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium",
        config.className,
        className
      )}
    >
      {config.label}
    </span>
  );
}
