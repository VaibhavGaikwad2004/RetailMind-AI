
import { useEffect, useState } from "react";
import {
  Package,
  AlertTriangle,
  ShoppingCart,
  Banknote,
  RefreshCw,
} from "lucide-react";

import {
  getInventoryRecommendations,
  getInventoryRisks,
} from "../services/retailmindService";

export default function Inventory() {
  const [recommendations, setRecommendations] = useState([]);
  const [risks, setRisks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchInventoryData = async () => {
    try {
      setLoading(true);
      setError("");

      const [recommendationResponse, riskResponse] = await Promise.all([
        getInventoryRecommendations(),
        getInventoryRisks(),
      ]);

      if (!recommendationResponse.success || !riskResponse.success) {
        throw new Error("Unable to load inventory data.");
      }

      setRecommendations(recommendationResponse.data || []);
      setRisks(riskResponse.data || []);
    } catch (err) {
      console.error("Inventory API error:", err);
      setError("Unable to load inventory recommendations and risk data.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchInventoryData();
  }, []);

  const formatNumber = (value) =>
    Number(value || 0).toLocaleString("en-GB", {
      maximumFractionDigits: 2,
    });

  const formatCurrency = (value) =>
    new Intl.NumberFormat("en-GB", {
      style: "currency",
      currency: "GBP",
      maximumFractionDigits: 2,
    }).format(Number(value || 0));

  // Procurement calculations
  const totalOrderQuantity = recommendations.reduce(
    (sum, item) => sum + Number(item.forecast_order_qty || 0),
    0
  );

  const totalProcurementCost = recommendations.reduce(
    (sum, item) => sum + Number(item.forecast_order_cost || 0),
    0
  );

  // Correct risk field: inventory_risk
  const getRisk = (item) =>
    String(item.inventory_risk || "UNKNOWN").toUpperCase();

  const criticalCount = risks.filter(
    (item) => getRisk(item) === "CRITICAL"
  ).length;

  const highCount = risks.filter(
    (item) => getRisk(item) === "HIGH"
  ).length;

  const mediumCount = risks.filter(
    (item) => getRisk(item) === "MEDIUM"
  ).length;

  const lowCount = risks.filter(
    (item) => getRisk(item) === "LOW"
  ).length;

  const metrics = [
    {
      title: "Products Monitored",
      value: formatNumber(recommendations.length),
      subtitle: "Products in inventory analysis",
      icon: Package,
      color: "blue",
    },
    {
      title: "Critical Risk Products",
      value: formatNumber(criticalCount),
      subtitle: "Require immediate attention",
      icon: AlertTriangle,
      color: "red",
    },
    {
      title: "Recommended Order",
      value: formatNumber(totalOrderQuantity),
      subtitle: "Total units to replenish",
      icon: ShoppingCart,
      color: "purple",
    },
    {
      title: "Estimated Procurement",
      value: formatCurrency(totalProcurementCost),
      subtitle: "Estimated purchase cost",
      icon: Banknote,
      color: "emerald",
    },
  ];

  const riskStyles = {
    CRITICAL: "bg-red-500/10 text-red-400 border-red-500/20",
    HIGH: "bg-orange-500/10 text-orange-400 border-orange-500/20",
    MEDIUM: "bg-yellow-500/10 text-yellow-400 border-yellow-500/20",
    LOW: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20",
    UNKNOWN: "bg-zinc-500/10 text-zinc-400 border-zinc-500/20",
  };

  return (
    <div className="space-y-8">
      {/* Page Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-sm text-blue-400">
            WORKSPACE / INVENTORY
          </p>
          <h1 className="mt-2 text-3xl font-bold text-white">
            Inventory Intelligence
          </h1>
          <p className="mt-2 text-sm text-gray-500">
            Monitor stock risk and optimize replenishment using demand forecasts.
          </p>
        </div>

        <button
          onClick={fetchInventoryData}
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
          Loading inventory intelligence...
        </div>
      )}

      {!loading && error && (
        <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-6">
          <p className="text-sm text-red-400">{error}</p>
          <button
            onClick={fetchInventoryData}
            className="mt-4 rounded-lg bg-red-500/10 px-4 py-2 text-sm text-red-300"
          >
            Try Again
          </button>
        </div>
      )}

      {!loading && !error && (
        <>
          {/* KPI Cards */}
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
            {metrics.map((metric) => {
              const Icon = metric.icon;

              const colors = {
                blue: "bg-blue-500/10 text-blue-400",
                red: "bg-red-500/10 text-red-400",
                purple: "bg-purple-500/10 text-purple-400",
                emerald: "bg-emerald-500/10 text-emerald-400",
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

          {/* Risk Distribution */}
          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Inventory Risk Distribution
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Heuristic classification of monitored products
            </p>

            <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
              {[
                {
                  name: "Critical",
                  count: criticalCount,
                  color: "text-red-400",
                  background: "bg-red-500/10",
                },
                {
                  name: "High",
                  count: highCount,
                  color: "text-orange-400",
                  background: "bg-orange-500/10",
                },
                {
                  name: "Medium",
                  count: mediumCount,
                  color: "text-yellow-400",
                  background: "bg-yellow-500/10",
                },
                {
                  name: "Low",
                  count: lowCount,
                  color: "text-emerald-400",
                  background: "bg-emerald-500/10",
                },
              ].map((item) => (
                <div
                  key={item.name}
                  className={`rounded-xl border border-white/5 p-5 ${item.background}`}
                >
                  <p className={`text-sm font-medium ${item.color}`}>
                    {item.name} Risk
                  </p>
                  <h3 className={`mt-3 text-3xl font-bold ${item.color}`}>
                    {item.count}
                  </h3>
                  <p className="mt-1 text-xs text-gray-500">
                    Products
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Replenishment Table */}
          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Forecast-Based Replenishment
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Recommended purchase quantities based on forecast demand,
              lead time and safety stock
            </p>

            <div className="mt-5 overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
                    <th className="px-4 py-3">Product</th>
                    <th className="px-4 py-3 text-right">Current Stock</th>
                    <th className="px-4 py-3 text-right">Reorder Point</th>
                    <th className="px-4 py-3 text-right">Order Quantity</th>
                    <th className="px-4 py-3 text-right">Order Cost</th>
                  </tr>
                </thead>

                <tbody>
                  {recommendations.map((item) => (
                    <tr
                      key={item.stock_code}
                      className="border-b border-white/5 hover:bg-white/[0.03]"
                    >
                      <td className="px-4 py-4">
                        <p className="text-sm font-medium text-white">
                          {item.stock_code}
                        </p>
                        <p className="mt-1 text-xs text-gray-500">
                          {item.product_name}
                        </p>
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.current_stock)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm text-gray-400">
                        {formatNumber(item.forecast_reorder_point)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm font-semibold text-purple-400">
                        {formatNumber(item.forecast_order_qty)}
                      </td>
                      <td className="px-4 py-4 text-right text-sm font-semibold text-emerald-400">
                        {formatCurrency(item.forecast_order_cost)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Risk Assessment Table */}
          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              Product Inventory Risk Assessment
            </h2>
            <p className="mt-1 text-xs text-gray-500">
              Risk levels based on estimated stock coverage and supplier lead time
            </p>

            <div className="mt-5 overflow-x-auto">
              <table className="w-full text-left">
                <thead>
                  <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
                    <th className="px-4 py-3">Product</th>
                    <th className="px-4 py-3 text-right">Current Stock</th>
                    <th className="px-4 py-3 text-right">Daily Demand</th>
                    <th className="px-4 py-3 text-right">Lead Time</th>
                    <th className="px-4 py-3 text-right">Coverage Days</th>
                    <th className="px-4 py-3 text-center">Risk Level</th>
                  </tr>
                </thead>

                <tbody>
                  {risks.map((item) => {
                    const risk = getRisk(item);

                    const dailyDemand = Number(
                      item.forecast_daily_demand || 0
                    );

                    const coverageDays =
                      dailyDemand > 0
                        ? Number(item.current_stock || 0) / dailyDemand
                        : 0;

                    return (
                      <tr
                        key={item.stock_code}
                        className="border-b border-white/5 hover:bg-white/[0.03]"
                      >
                        <td className="px-4 py-4 text-sm font-medium text-white">
                          {item.stock_code}
                        </td>

                        <td className="px-4 py-4 text-right text-sm text-gray-400">
                          {formatNumber(item.current_stock)}
                        </td>

                        <td className="px-4 py-4 text-right text-sm text-gray-400">
                          {formatNumber(dailyDemand)}
                        </td>

                        <td className="px-4 py-4 text-right text-sm text-gray-400">
                          {formatNumber(item.supplier_lead_time_days)} days
                        </td>

                        <td className="px-4 py-4 text-right text-sm text-gray-400">
                          {formatNumber(coverageDays)} days
                        </td>

                        <td className="px-4 py-4 text-center">
                          <span
                            className={`rounded-full border px-3 py-1 text-xs font-semibold ${
                              riskStyles[risk] || riskStyles.UNKNOWN
                            }`}
                          >
                            {risk}
                          </span>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>

          {/* Limitations */}
          <div className="rounded-xl border border-yellow-500/20 bg-yellow-500/5 p-5">
            <h3 className="text-sm font-semibold text-yellow-300">
              Inventory Data Limitations
            </h3>
            <p className="mt-2 text-sm leading-6 text-gray-400">
              Inventory stock levels, supplier lead times and unit costs
              are synthetic demonstration data. Risk categories are
              heuristic estimates, not calibrated stockout probabilities.
              Coverage days are calculated using current stock divided by
              forecast daily demand. Validate these recommendations against
              real inventory and supplier data before making procurement decisions.
            </p>
          </div>
        </>
      )}
    </div>
  );
}
