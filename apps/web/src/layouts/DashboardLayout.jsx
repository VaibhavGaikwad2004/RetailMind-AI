
import { Outlet } from "react-router-dom";
import { Bell, Search, CircleUserRound } from "lucide-react";
import Sidebar from "./Sidebar";

export default function DashboardLayout() {
  return (
    <div className="min-h-screen bg-[#09090b] text-gray-100">
      {/* Sidebar */}
      <Sidebar />

      {/* Main Content */}
      <main className="ml-64 min-h-screen">
        {/* Top Navigation */}
        <header className="sticky top-0 z-30 flex h-20 items-center justify-between border-b border-white/10 bg-[#09090b]/90 px-8 backdrop-blur-xl">
          <div>
            <h2 className="text-sm font-semibold text-white">
              Retail Intelligence
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Business monitoring and decision support
            </p>
          </div>

          <div className="flex items-center gap-5">
            <div className="hidden items-center gap-2 rounded-lg border border-white/10 bg-white/5 px-3 py-2 md:flex">
              <Search size={16} className="text-gray-500" />
              <span className="text-xs text-gray-500">
                RetailMind AI
              </span>
            </div>

            <button
              className="relative text-gray-400 transition hover:text-white"
              aria-label="Notifications"
            >
              <Bell size={19} />
            </button>

            <div className="flex items-center gap-2 border-l border-white/10 pl-5">
              <CircleUserRound size={27} className="text-blue-400" />
              <span className="hidden text-sm text-gray-300 sm:block">
                Administrator
              </span>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <section className="p-8">
          <Outlet />
        </section>
      </main>
    </div>
  );
}
