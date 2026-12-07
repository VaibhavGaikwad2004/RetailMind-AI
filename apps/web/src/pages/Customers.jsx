
import { useEffect, useState } from "react";
import {
  Users,
  Crown,
  AlertTriangle,
  UserPlus,
  UserX,
  RefreshCw,
} from "lucide-react";

import {
  PieChart,
  Pie,
  Cell,
  ResponsiveContainer,
  Tooltip,
  Legend,
} from "recharts";

import {
  getCustomerSegments,
  getTopCustomers,
} from "../services/retailmindService";

const SEGMENT_COLORS = {
  "High-Value Loyal Customers": "#10b981",
  "At-Risk Valuable Customers": "#f59e0b",
  "Recent Developing Customers": "#3b82f6",
  "Inactive Low-Value Customers": "#71717a",
};

const SEGMENT_ICONS = {
  "High-Value Loyal Customers": Crown,
  "At-Risk Valuable Customers": AlertTriangle,
  "Recent Developing Customers": UserPlus,
  "Inactive Low-Value Customers": UserX,
};

export default function Customers() {
  const [segments, setSegments] = useState([]);
  const [topCustomers, setTopCustomers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchCustomerData = async () => {
    try {
      setLoading(true);
      setError("");

      const [segmentResponse, customerResponse] = await Promise.all([
        getCustomerSegments(),
        getTopCustomers(10),
      ]);

      if (!segmentResponse.success || !customerResponse.success) {
        throw new Error("Unable to load customer data.");
      }

      setSegments(segmentResponse.data);
      setTopCustomers(customerResponse.data);
    } catch (err) {
      console.error("Customer API error:", err);
      setError("Unable to load customer intelligence data.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCustomerData();
  }, []);

  const formatNumber = (value) =>
    Number(value || 0).toLocaleString("en-GB");

  const formatCurrency = (value) =>
    new Intl.NumberFormat("en-GB", {
      style: "currency",
      currency: "GBP",
      maximumFractionDigits: 2,
    }).format(Number(value || 0));

  const totalCustomers = segments.reduce(
    (sum, item) => sum + Number(item.customers || 0),
    0
  );

  const totalSegmentRevenue = segments.reduce(
    (sum, item) => sum + Number(item.revenue || 0),
    0
  );

  const totalOrders = topCustomers.reduce(
    (sum, customer) => sum + Number(customer.orders || 0),
    0
  );

  const chartData = segments.map((item) => ({
    name: item.customer_segment,
    value: Number(item.customers || 0),
  }));

  const customerMetrics = [
    {
      title: "Identified Customers",
      value: formatNumber(totalCustomers),
      subtitle: "Customers with customer IDs",
      icon: Users,
      color: "blue",
    },
    {
      title: "Segment Revenue",
      value: formatCurrency(totalSegmentRevenue),
      subtitle: "Revenue from identified customers",
      icon: Crown,
      color: "emerald",
    },
    {
      title: "Customer Segments",
      value: formatNumber(segments.length),
      subtitle: "RFM-based customer groups",
      icon: UserPlus,
      color: "purple",
    },
    {
      title: "Top Customer Orders",
      value: formatNumber(totalOrders),
      subtitle: "Combined orders of displayed top customers",
      icon: AlertTriangle,
      color: "orange",
    },
  ];

  return (
    <div className="space-y-8">

      {/* Page Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-sm text-blue-400">
            WORKSPACE / CUSTOMERS
          </p>

          <h1 className="mt-2 text-3xl font-bold text-white">
            Customer Intelligence
          </h1>

          <p className="mt-2 text-sm text-gray-500">
            Understand customer value, loyalty, and purchasing behaviour.
          </p>
        </div>

        <button
          onClick={fetchCustomerData}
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

      {/* Loading */}
      {loading && (
        <div className="rounded-xl border border-white/10 bg-[#111318] p-8 text-center text-gray-400">
          Loading customer intelligence...
        </div>
      )}

      {/* Error */}
      {!loading && error && (
        <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-6">
          <p className="text-sm text-red-400">{error}</p>

          <button
            onClick={fetchCustomerData}
            className="mt-4 rounded-lg bg-red-500/10 px-4 py-2 text-sm text-red-300"
          >
            Try Again
          </button>
        </div>
      )}

      {/* Customer Dashboard */}
      {!loading && !error && (
        <>
          {/* KPI Cards */}
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
            {customerMetrics.map((metric) => {
              const Icon = metric.icon;

              const colors = {
                blue: "bg-blue-500/10 text-blue-400",
                emerald: "bg-emerald-500/10 text-emerald-400",
                purple: "bg-purple-500/10 text-purple-400",
                orange: "bg-orange-500/10 text-orange-400",
              };

              return (
                <div
                  key={metric.title}
                  className="rounded-xl border border-white/10 bg-[#111318] p-5"
                >
                  <div className="flex items-center justify-between">
                    <p className="text-sm text-gray-400">
                      {metric.title}
                    </p>

                    <div className={`rounded-lg p-2 ${colors[metric.color]}`}>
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

          {/* Segment Distribution */}
          <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">

            {/* Pie Chart */}
            <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
              <h2 className="text-lg font-semibold text-white">
                Customer Segment Distribution
              </h2>

              <p className="mt-1 text-xs text-gray-500">
                Distribution of identified customers across RFM segments
              </p>

              <div className="mt-5 h-80">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={chartData}
                      dataKey="value"
                      nameKey="name"
                      cx="50%"
                      cy="45%"
                      innerRadius={65}
                      outerRadius={105}
                      paddingAngle={4}
                    >
                      {chartData.map((entry) => (
                        <Cell
                          key={entry.name}
                          fill={SEGMENT_COLORS[entry.name] || "#64748b"}
                        />
                      ))}
                    </Pie>

                    <Tooltip
                      contentStyle={{
                        backgroundColor: "#18181b",
                        border: "1px solid #3f3f46",
                        borderRadius: "10px",
                        color: "#fff",
                      }}
                      formatter={(value) => [
                        formatNumber(value),
                        "Customers",
                      ]}
                    />

                    <Legend
                      formatter={(value) => (
                        <span className="text-xs text-gray-400">
                          {value}
                        </span>
                      )}
                    />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Segment Details */}
            <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
              <h2 className="text-lg font-semibold text-white">
                Customer Segment Analysis
              </h2>

              <p className="mt-1 text-xs text-gray-500">
                Customer count and revenue contribution
              </p>

              <div className="mt-6 space-y-5">
                {segments.map((segment) => {
                  const Icon =
                    SEGMENT_ICONS[segment.customer_segment] || Users;

                  const percentage =
                    totalCustomers > 0
                      ? (Number(segment.customers) / totalCustomers) * 100
                      : 0;

                  return (
                    <div key={segment.customer_segment}>
                      <div className="flex items-center justify-between gap-3">
                        <div className="flex items-center gap-2">
                          <Icon
                            size={17}
                            style={{
                              color:
                                SEGMENT_COLORS[segment.customer_segment],
                            }}
                          />

                          <span className="text-sm text-gray-300">
                            {segment.customer_segment}
                          </span>
                        </div>

                        <span className="text-sm font-semibold text-white">
                          {formatNumber(segment.customers)}
                        </span>
                      </div>

                      <div className="mt-2 h-2 overflow-hidden rounded-full bg-white/5">
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${percentage}%`,
                            backgroundColor:
                              SEGMENT_COLORS[segment.customer_segment],
                          }}
                        />
                      </div>

                      <p className="mt-2 text-xs text-gray-500">
                        {percentage.toFixed(1)}% of customers
                        {" · "}
                        {formatCurrency(segment.revenue)} revenue
                      </p>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>

          {/* Top Customers Table */}
          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <div className="mb-6">
              <h2 className="text-lg font-semibold text-white">
                Highest Spending Customers
              </h2>

              <p className="mt-1 text-xs text-gray-500">
                Top 10 customers ranked by merchandise sales value
              </p>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
                    <th className="px-4 py-3">Rank</th>
                    <th className="px-4 py-3">Customer ID</th>
                    <th className="px-4 py-3">Orders</th>
                    <th className="px-4 py-3 text-right">Sales Value</th>
                  </tr>
                </thead>

                <tbody>
                  {topCustomers.map((customer, index) => (
                    <tr
                      key={customer.customer_id}
                      className="border-b border-white/5 transition hover:bg-white/[0.03]"
                    >
                      <td className="px-4 py-4 text-sm text-gray-500">
                        #{index + 1}
                      </td>

                      <td className="px-4 py-4 text-sm font-medium text-white">
                        {customer.customer_id}
                      </td>

                      <td className="px-4 py-4 text-sm text-gray-400">
                        {formatNumber(customer.orders)}
                      </td>

                      <td className="px-4 py-4 text-right text-sm font-semibold text-emerald-400">
                        {formatCurrency(customer.revenue)}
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
