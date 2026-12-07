
import { useEffect, useState } from "react";
import { Globe, Receipt, Users, Package, RefreshCw } from "lucide-react";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

import { getCountryPerformance } from "../services/retailmindService";

export default function Sales() {
  const [countries, setCountries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchSalesData = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await getCountryPerformance(10);

      if (!response.success) {
        throw new Error("Unable to load sales data.");
      }

      setCountries(response.data);
    } catch (err) {
      console.error("Sales API error:", err);
      setError("Unable to load country sales data.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchSalesData();
  }, []);

  const formatNumber = (value) =>
    Number(value || 0).toLocaleString("en-GB");

  const formatCurrency = (value) =>
    new Intl.NumberFormat("en-GB", {
      style: "currency",
      currency: "GBP",
      maximumFractionDigits: 2,
    }).format(Number(value || 0));

  const totalSales = countries.reduce(
    (sum, item) => sum + Number(item.revenue || 0),
    0
  );

  const totalOrders = countries.reduce(
    (sum, item) => sum + Number(item.orders || 0),
    0
  );

  const totalQuantity = countries.reduce(
    (sum, item) => sum + Number(item.quantity_sold || 0),
    0
  );

  const totalCustomers = countries.reduce(
    (sum, item) => sum + Number(item.customers || 0),
    0
  );

  const metrics = [
    {
      title: "Sales Value",
      value: formatCurrency(totalSales),
      subtitle: "Across displayed countries",
      icon: Globe,
    },
    {
      title: "Orders",
      value: formatNumber(totalOrders),
      subtitle: "Orders across displayed countries",
      icon: Receipt,
    },
    {
      title: "Quantity Sold",
      value: formatNumber(totalQuantity),
      subtitle: "Total merchandise units",
      icon: Package,
    },
    {
      title: "Customers",
      value: formatNumber(totalCustomers),
      subtitle: "Country-level customer counts",
      icon: Users,
    },
  ];

  const chartData = countries.map((item) => ({
    country: item.country,
    sales: Number(item.revenue || 0),
  }));

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-sm text-blue-400">
            WORKSPACE / SALES ANALYTICS
          </p>
          <h1 className="mt-2 text-3xl font-bold text-white">
            Sales Analytics
          </h1>
          <p className="mt-2 text-sm text-gray-500">
            Explore geographical sales performance and retail transactions.
          </p>
        </div>

        <button
          onClick={fetchSalesData}
          disabled={loading}
          className="flex items-center gap-2 rounded-lg border border-white/10 bg-white/5 px-4 py-2.5 text-sm text-gray-300 hover:bg-white/10 disabled:opacity-50"
        >
          <RefreshCw
            size={16}
            className={loading ? "animate-spin" : ""}
          />
          Refresh Data
        </button>
      </div>

      {loading && (
        <div className="rounded-xl border border-white/10 bg-[#111318] p-8 text-center text-gray-400">
          Loading sales analytics...
        </div>
      )}

      {!loading && error && (
        <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-6">
          <p className="text-sm text-red-400">{error}</p>
          <button
            onClick={fetchSalesData}
            className="mt-4 rounded-lg bg-red-500/10 px-4 py-2 text-sm text-red-300"
          >
            Try Again
          </button>
        </div>
      )}

      {!loading && !error && (
        <>
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
            {metrics.map((metric) => {
              const Icon = metric.icon;

              return (
                <div
                  key={metric.title}
                  className="rounded-xl border border-white/10 bg-[#111318] p-5"
                >
                  <div className="flex items-center justify-between">
                    <p className="text-sm text-gray-400">
                      {metric.title}
                    </p>
                    <div className="rounded-lg bg-blue-500/10 p-2 text-blue-400">
                      <Icon size={19} />
                    </div>
                  </div>

                  <h3 className="mt-5 text-2xl font-bold text-white">
                    {metric.value}
                  </h3>

                  <p className="mt-2 text-xs text-gray-500">
                    {metric.subtitle}
                  </p>
                </div>
              );
            })}
          </div>

          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Top 10 Countries by Sales Value
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Geographical comparison of merchandise sales value
            </p>

            <div className="mt-6 h-96">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart
                  data={chartData}
                  margin={{ top: 10, right: 20, left: 20, bottom: 10 }}
                >
                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke="#27272a"
                  />
                  <XAxis
                    dataKey="country"
                    stroke="#71717a"
                    tick={{ fill: "#a1a1aa", fontSize: 11 }}
                    angle={-25}
                    textAnchor="end"
                    height={70}
                  />
                  <YAxis
                    stroke="#71717a"
                    tick={{ fill: "#a1a1aa", fontSize: 11 }}
                    tickFormatter={(value) =>
                      `£${(value / 1000).toFixed(0)}k`
                    }
                  />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: "#18181b",
                      border: "1px solid #3f3f46",
                      borderRadius: "10px",
                      color: "#fff",
                    }}
                    formatter={(value) => [
                      formatCurrency(value),
                      "Sales Value",
                    ]}
                  />
                  <Bar
                    dataKey="sales"
                    fill="#3b82f6"
                    radius={[5, 5, 0, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Country Sales Performance
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Ranked by merchandise sales value
            </p>

            <div className="mt-5 overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
                    <th className="px-4 py-3">Rank</th>
                    <th className="px-4 py-3">Country</th>
                    <th className="px-4 py-3 text-right">Sales Value</th>
                    <th className="px-4 py-3 text-right">Orders</th>
                    <th className="px-4 py-3 text-right">Quantity</th>
                    <th className="px-4 py-3 text-right">Customers</th>
                  </tr>
                </thead>

                <tbody>
                  {countries.map((item, index) => (
                    <tr
                      key={item.country}
                      className="border-b border-white/5 hover:bg-white/[0.03]"
                    >
                      <td className="px-4 py-4 text-sm text-gray-500">
                        #{index + 1}
                      </td>
                      <td className="px-4 py-4 text-sm font-medium text-white">
                        {item.country}
                      </td>
                      <td className="px-4 py-4 text-right text-sm font-semibold text-emerald-400">
                        {formatCurrency(item.revenue)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.orders)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.quantity_sold)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.customers)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
