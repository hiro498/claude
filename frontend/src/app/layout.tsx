import type { Metadata } from "next";
import "./globals.css";
import { Providers } from "./providers";

export const metadata: Metadata = {
  title: "Hydra - SEO Platform",
  description: "Hydra SEO Keyword Discovery Platform",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ja">
      <body>
        <Providers>
          <div className="min-h-screen flex flex-col">
            <header className="bg-white border-b border-gray-200 px-6 py-4 flex items-center gap-4">
              <span className="text-xl font-bold text-brand-600">Hydra</span>
              <nav className="flex items-center gap-4 text-sm text-gray-600">
                <a href="/projects" className="hover:text-brand-600 transition-colors">プロジェクト</a>
                <a href="/keywords" className="hover:text-brand-600 transition-colors">キーワード管理</a>
                <a href="/keywords/discovery" className="hover:text-brand-600 transition-colors">キーワード発見</a>
                <a href="/keywords/groups" className="hover:text-brand-600 transition-colors">グループ管理</a>
              </nav>
            </header>
            <main className="flex-1 px-6 py-6 max-w-7xl mx-auto w-full">
              {children}
            </main>
          </div>
        </Providers>
      </body>
    </html>
  );
}
