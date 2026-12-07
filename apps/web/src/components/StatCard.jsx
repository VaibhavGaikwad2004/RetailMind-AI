
export default function StatCard({
  title,
  value,
  subtitle,
  icon: Icon,
  color = "blue",
}) {
  const colors = {
    blue: "bg-blue-500/10 text-blue-400",
    emerald: "bg-emerald-500/10 text-emerald-400",
    purple: "bg-purple-500/10 text-purple-400",
    orange: "bg-orange-500/10 text-orange-400",
  };

  return (
    <div className="rounded-xl border border-white/10 bg-[#111318] p-5 transition hover:border-white/20">
      <div className="flex items-center justify-between">
        <p className="text-sm font-medium text-gray-400">
          {title}
        </p>

        {Icon && (
          <div className={`rounded-lg p-2 ${colors[color] || colors.blue}`}>
            <Icon size={19} />
          </div>
        )}
      </div>

      <h3 className="mt-5 text-2xl font-bold tracking-tight text-white">
        {value}
      </h3>

      {subtitle && (
        <p className="mt-2 text-xs text-gray-500">
          {subtitle}
        </p>
      )}
    </div>
  );
}
