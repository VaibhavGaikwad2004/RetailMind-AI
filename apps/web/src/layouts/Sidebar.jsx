
import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  Globe,
  Users,
  TrendingUp,
  Package,
  Bot,
  Store,
  ChevronLeft,
} from "lucide-react";

const navigation = [
  { name: "Overview", path: "/", icon: LayoutDashboard },
  { name: "Sales Analytics", path: "/sales", icon: Globe },
  { name: "Customers", path: "/customers", icon: Users },
  { name: "Forecasting", path: "/forecasting", icon: TrendingUp },
  { name: "Inventory", path: "/inventory", icon: Package },
  { name: "AI Assistant", path: "/assistant", icon: Bot },
];

export default function Sidebar() {
  return (
    <aside className="fixed left-0 top-0 z-40 flex h-screen w-64 flex-col border-r border-white/10 bg-[#0d1117]">
      {/* Brand */}
      <div className="flex h-20 items-center gap-3 border-b border-white/10 px-6">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-blue-600">
          <Store size={23} className="text-white" />
        </div>

        <div>
          <h1 className="text-lg font-bold tracking-wide text-white">
            RetailMind
          </h1>
          <p className="text-xs text-gray-500">AI Intelligence Platform</p>
        </div>
      </div>

      {/* Navigation */}
      <div className="px-4 pt-7">
        <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-widest text-gray-500">
          Workspace
        </p>

        <nav className="space-y-2">
          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <NavLink
                key={item.path}
                to={item.path}
                end={item.path === "/"}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-3 text-sm font-medium transition-all ${
                    isActive
                      ? "bg-blue-600/15 text-blue-400"
                      : "text-gray-400 hover:bg-white/5 hover:text-white"
                  }`
                }
              >
                <Icon size={19} />
                {item.name}
              </NavLink>
            );
          })}
        </nav>
      </div>

      {/* Footer */}
      <div className="mt-auto border-t border-white/10 p-5">
        <div className="rounded-xl bg-white/5 p-4">
          <div className="flex items-center gap-2">
            <span className="h-2 w-2 rounded-full bg-emerald-400" />
            <span className="text-xs font-medium text-gray-300">
              Platform Online
            </span>
          </div>
          <p className="mt-2 text-xs text-gray-500">
            Retail intelligence powered by AI
          </p>
        </div>

        <p className="mt-4 text-center text-xs text-gray-600">
          RetailMind AI · v1.0
        </p>
      </div>
    </aside>
  );
}
