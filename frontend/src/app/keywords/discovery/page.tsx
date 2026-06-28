import { KeywordDiscoveryForm } from "@/components/keywords/KeywordDiscoveryForm";

const DEFAULT_PROJECT_ID = 1;

export default function KeywordDiscoveryPage() {
  return (
    <div className="max-w-2xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">キーワード発見</h1>
        <p className="text-sm text-gray-500 mt-1">
          AIがシードキーワードから関連キーワードを自動発見します
        </p>
      </div>
      <KeywordDiscoveryForm projectId={DEFAULT_PROJECT_ID} />
    </div>
  );
}
