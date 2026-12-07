
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

export default function CountrySalesChart({ data }) {
  const chartData = data.slice(0, 8).map((item) => ({
    country: item.country,
    sales: Number(item.revenue || 0),
  }));

  return (
    <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
      <div className="mb-6">
        <h2 className="text-lg font-semibold text-white">
          Sales by Country
        </h2>
        <p className="mt-1 text-xs text-gray-500">
          Top 8 countries by merchandise sales value
        </p>
      </div>

      <div className="h-80 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={chartData}
            margin={{ top: 10, right: 10, left: 10, bottom: 10 }}
          >
            <CartesianGrid
              strokeDasharray="3 3"
              stroke="#27272a"
              vertical={false}
            />

            <XAxis
              dataKey="country"
              stroke="#71717a"
              tick={{ fill: "#a1a1aa", fontSize: 11 }}
              tickLine={false}
              axisLine={false}
            />

            <YAxis
              stroke="#71717a"
              tick={{ fill: "#a1a1aa", fontSize: 11 }}
              tickLine={false}
              axisLine={false}
              tickFormatter={(value) => `£${(value / 1000).toFixed(0)}k`}
            />

            <Tooltip
              contentStyle={{
                backgroundColor: "#18181b",
                border: "1px solid #3f3f46",
                borderRadius: "10px",
                color: "#fff",
              }}
              formatter={(value) => [
                `£${Number(value).toLocaleString("en-GB", {
                  maximumFractionDigits: 2,
                })}`,
                "Sales",
              ]}
            />

            <Bar
              dataKey="sales"
              fill="#3b82f6"
              radius={[5, 5, 0, 0]}
              maxBarSize={55}
            />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
