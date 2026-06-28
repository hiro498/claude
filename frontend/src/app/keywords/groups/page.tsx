import { KeywordGroupManager } from "@/components/keywords/KeywordGroupManager";

const DEFAULT_PROJECT_ID = 1;

export default function KeywordGroupsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">グループ管理</h1>
        <p className="text-sm text-gray-500 mt-1">キーワードをグループに整理・管理します</p>
      </div>
      <KeywordGroupManager projectId={DEFAULT_PROJECT_ID} />
    </div>
  );
}
