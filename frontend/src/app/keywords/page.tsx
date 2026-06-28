import { KeywordTable } from "@/components/keywords/KeywordTable";

const DEFAULT_PROJECT_ID = 1;

export default function KeywordsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">キーワード管理</h1>
        <p className="text-sm text-gray-500 mt-1">発見されたキーワードの一覧・管理</p>
      </div>
      <KeywordTable projectId={DEFAULT_PROJECT_ID} />
    </div>
  );
}
