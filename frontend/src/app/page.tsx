import Link from "next/link";

export default function HomePage() {
  return (
    <div className="flex flex-col gap-8">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Hydra</h1>
        <p className="text-gray-500 mt-1">広告戦略OS</p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 max-w-xl">
        <Link
          href="/projects"
          className="bg-white border border-gray-200 rounded-lg p-5 hover:shadow-sm hover:border-brand-300 transition-all"
        >
          <h2 className="text-base font-semibold text-gray-900">プロジェクト</h2>
          <p className="text-sm text-gray-500 mt-1">プロジェクトの管理・作成</p>
        </Link>

        <Link
          href="/keywords"
          className="bg-white border border-gray-200 rounded-lg p-5 hover:shadow-sm hover:border-brand-300 transition-all"
        >
          <h2 className="text-base font-semibold text-gray-900">キーワード</h2>
          <p className="text-sm text-gray-500 mt-1">キーワード管理・発見</p>
        </Link>
      </div>
    </div>
  );
}
