import Link from "next/link";

export default function HomePage() {
  return (
    <div className="max-w-2xl mx-auto py-16 text-center space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Hydra SEO Platform</h1>
      <p className="text-gray-500">Sprint08 — Keyword Discovery</p>
      <div className="flex justify-center gap-4 flex-wrap">
        <Link
          href="/keywords"
          className="px-6 py-3 bg-brand-600 text-white rounded-md hover:bg-brand-700 font-medium transition-colors"
        >
          キーワード管理
        </Link>
        <Link
          href="/keywords/discovery"
          className="px-6 py-3 bg-white text-brand-600 border border-brand-600 rounded-md hover:bg-brand-50 font-medium transition-colors"
        >
          キーワードを発見する
        </Link>
        <Link
          href="/keywords/groups"
          className="px-6 py-3 bg-white text-gray-700 border border-gray-300 rounded-md hover:bg-gray-50 font-medium transition-colors"
        >
          グループ管理
        </Link>
      </div>
    </div>
  );
}
