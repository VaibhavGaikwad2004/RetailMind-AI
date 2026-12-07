
import { useEffect, useState } from "react";
import {
  TrendingUp,
  Target,
  Activity,
  BarChart3,
  RefreshCw,
} from "lucide-react";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

import { getForecastingPerformance } from "../services/retailmindService";

export default function Forecasting() {
  const [performance, setPerformance] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchForecastingData = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await getForecastingPerformance();

      if (!response.success) {
        throw new Error("Unable to load forecasting data.");
      }

      setPerformance(response.data);
    } catch (err) {
      console.error("Forecasting API error:", err);
      setError("Unable to load forecasting performance.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchForecastingData();
  }, []);

  const formatNumber = (value) =>
    Number(value || 0).toLocaleString("en-GB", {
      maximumFractionDigits: 2,
    });

  const averageWAPE =
    performance.length > 0
      ? performance.reduce(
          (sum, item) => sum + Number(item.average_WAPE || 0),
          0
        ) / performance.length
      : 0;

  const averageMAE =
    performance.length > 0
      ? performance.reduce(
          (sum, item) => sum + Number(item.average_MAE || 0),
          0
        ) / performance.length
      : 0;

  const averageRMSE =
    performance.length > 0
      ? performance.reduce(
          (sum, item) => sum + Number(item.average_RMSE || 0),
          0
        ) / performance.length
      : 0;

  const metrics = [
    {
      title: "Products Evaluated",
      value: formatNumber(performance.length),
      subtitle: "Products in validation leaderboard",
      icon: Target,
    },
    {
      title: "Average WAPE",
      value: `${formatNumber(averageWAPE)}%`,
      subtitle: "Mean across evaluated products",
      icon: TrendingUp,
    },
    {
      title: "Average MAE",
      value: formatNumber(averageMAE),
      subtitle: "Mean absolute error",
      icon: Activity,
    },
    {
      title: "Average RMSE",
      value: formatNumber(averageRMSE),
      subtitle: "Root mean squared error",
      icon: BarChart3,
    },
  ];

  const chartData = performance.map((item) => ({
    product: item.stock_code,
    WAPE: Number(item.average_WAPE || 0),
  }));

  return (
    <div className="space-y-8">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-sm text-blue-400">
            WORKSPACE / FORECASTING
          </p>
          <h1 className="mt-2 text-3xl font-bold text-white">
            Demand Forecasting
          </h1>
          <p className="mt-2 text-sm text-gray-500">
            Evaluate forecasting models and monitor product-level prediction accuracy.
          </p>
        </div>

        <button
          onClick={fetchForecastingData}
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
          Loading forecasting performance...
        </div>
      )}

      {!loading && error && (
        <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-6">
          <p className="text-sm text-red-400">{error}</p>
          <button
            onClick={fetchForecastingData}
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
              Forecasting Accuracy by Product
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Lower WAPE indicates better forecast accuracy
            </p>

            <div className="mt-6 h-80">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart
                  data={chartData}
                  margin={{ top: 10, right: 20, left: 10, bottom: 10 }}
                >
                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke="#27272a"
                  />
                  <XAxis
                    dataKey="product"
                    stroke="#71717a"
                    tick={{ fill: "#a1a1aa", fontSize: 12 }}
                  />
                  <YAxis
                    stroke="#71717a"
                    tick={{ fill: "#a1a1aa", fontSize: 12 }}
                    tickFormatter={(value) => `${value}%`}
                  />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: "#18181b",
                      border: "1px solid #3f3f46",
                      borderRadius: "10px",
                      color: "#fff",
                    }}
                    formatter={(value) => [
                      `${formatNumber(value)}%`,
                      "WAPE",
                    ]}
                  />
                  <Bar
                    dataKey="WAPE"
                    fill="#8b5cf6"
                    radius={[5, 5, 0, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Model Validation Leaderboard
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Selected forecasting model and rolling validation metrics for each product
            </p>

            <div className="mt-5 overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
                    <th className="px-4 py-3">Product</th>
                    <th className="px-4 py-3">Selected Model</th>
                    <th className="px-4 py-3 text-right">MAE</th>
                    <th className="px-4 py-3 text-right">RMSE</th>
                    <th className="px-4 py-3 text-right">WAPE</th>
                    <th className="px-4 py-3 text-right">WAPE Std</th>
                  </tr>
                </thead>

                <tbody>
                  {performance.map((item) => (
                    <tr
                      key={item.stock_code}
                      className="border-b border-white/5 hover:bg-white/[0.03]"
                    >
                      <td className="px-4 py-4 text-sm font-medium text-white">
                        {item.stock_code}
                      </td>
                      <td className="px-4 py-4 text-sm text-purple-400">
                        {item.model}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.average_MAE)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.average_RMSE)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm font-semibold text-emerald-400">
                        {formatNumber(item.average_WAPE)}%
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.WAPE_std)}%
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="rounded-xl border border-blue-500/20 bg-blue-500/5 p-5">
            <h3 className="text-sm font-semibold text-blue-300">
              Understanding the metrics
            </h3>
            <p className="mt-2 text-sm leading-6 text-gray-400">
              MAE measures average absolute forecast error. RMSE penalizes
              larger errors more heavily. WAPE expresses total absolute
              error relative to actual demand as a percentage. Lower values
              generally indicate better predictive performance.
            </p>
            <p className="mt-2 text-xs text-gray-500">
              These results come from rolling-origin validation on historical
              retail data, not live demand predictions.
            </p>
          </div>
        </>
      )}
    </div>
  );
}
