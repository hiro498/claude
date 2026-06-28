import { clsx } from "clsx";
import type { Project } from "@/types/project";
import { ProjectStatusBadge } from "./ProjectStatusBadge";
import { Button } from "@/components/ui/Button";

interface ProjectCardProps {
  project: Project;
  onEdit: (project: Project) => void;
  onDelete: (project: Project) => void;
  onView: (project: Project) => void;
  className?: string;
}

export function ProjectCard({ project, onEdit, onDelete, onView, className }: ProjectCardProps) {
  const createdAt = new Date(project.created_at).toLocaleDateString("ja-JP");

  return (
    <div
      className={clsx(
        "bg-white border border-gray-200 rounded-lg p-5 flex flex-col gap-3 hover:shadow-sm transition-shadow",
        className
      )}
    >
      <div className="flex items-start justify-between gap-2">
        <button
          onClick={() => onView(project)}
          className="text-left flex-1 min-w-0"
        >
          <h3 className="text-base font-semibold text-gray-900 truncate hover:text-brand-600 transition-colors">
            {project.name}
          </h3>
        </button>
        <ProjectStatusBadge status={project.status} />
      </div>

      {project.description && (
        <p className="text-sm text-gray-500 line-clamp-2">{project.description}</p>
      )}

      <div className="flex items-center justify-between mt-auto pt-2 border-t border-gray-100">
        <span className="text-xs text-gray-400">{createdAt}</span>
        <div className="flex items-center gap-2">
          <Button variant="ghost" size="sm" onClick={() => onEdit(project)}>
            編集
          </Button>
          <Button variant="danger" size="sm" onClick={() => onDelete(project)}>
            削除
          </Button>
        </div>
      </div>
    </div>
  );
}
