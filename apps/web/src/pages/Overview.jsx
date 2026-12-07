
import { useEffect, useState } from "react";
import {
  IndianRupee,
  Receipt,
  Package,
  Users,
  Globe,
  RefreshCw,
} from "lucide-react";

import StatCard from "../components/StatCard";
import CountrySalesChart from "../components/CountrySalesChart";

import {
  getBusinessOverview,
  getCountryPerformance,
} from "../services/retailmindService";

export default function Overview() {
  const [overview, setOverview] = useState(null);
  const [countries, setCountries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Fetch dashboard data
  const fetchOverview = async () => {
    try {
      setLoading(true);
      setError("");

      const [overviewResponse, countryResponse] = await Promise.all([
        getBusinessOverview(),
        getCountryPerformance(10),
      ]);

      if (!overviewResponse.success || !countryResponse.success) {
        throw new Error("Unable to load dashboard data.");
      }

      setOverview(overviewResponse.data);
      setCountries(countryResponse.data);
    } catch (err) {
      console.error("Dashboard API error:", err);

      setError(
        "Unable to connect to RetailMind API. Check whether FastAPI is running."
      );
    } finally {
      setLoading(false);
    }
  };

  // Load data when component mounts
  useEffect(() => {
    fetchOverview();
  }, []);

  // Number formatting
  const formatNumber = (value) =>
    Number(value || 0).toLocaleString("en-GB");

  // Currency formatting
  const formatCurrency = (value) =>
    new Intl.NumberFormat("en-GB", {
      style: "currency",
      currency: "GBP",
      maximumFractionDigits: 2,
    }).format(Number(value || 0));

  // KPI metrics
  const metrics = overview
    ? [
        {
          title: "Merchandise Sales Value",
          value: formatCurrency(overview.total_merchandise_sales),
          subtitle: "Historical merchandise sales",
          icon: IndianRupee,
          color: "blue",
        },
        {
          title: "Total Invoices",
          value: formatNumber(overview.unique_invoices),
          subtitle: "Unique customer invoices",
          icon: Receipt,
          color: "emerald",
        },
        {
          title: "Products",
          value: formatNumber(overview.unique_products),
          subtitle: "Unique merchandise products",
          icon: Package,
          color: "purple",
        },
        {
          title: "Identified Customers",
          value: formatNumber(overview.unique_customers),
          subtitle: "Customers with customer IDs",
          icon: Users,
          color: "orange",
        },
        {
          title: "Countries",
          value: formatNumber(overview.countries),
          subtitle: "Countries represented",
          icon: Globe,
          color: "blue",
        },
      ]
    : [];

  return (
    <div className="space-y-8">

      {/* Page Heading */}
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="text-sm text-blue-400">
            WORKSPACE / OVERVIEW
          </p>

          <h1 className="mt-2 text-3xl font-bold tracking-tight text-white">
            Business Overview
          </h1>

          <p className="mt-2 text-sm text-gray-500">
            Monitor your retail business performance and key metrics.
          </p>
        </div>

        <button
          onClick={fetchOverview}
          disabled={loading}
          className="flex items-center gap-2 rounded-lg border border-white/10 bg-white/5 px-4 py-2.5 text-sm text-gray-300 transition hover:bg-white/10 disabled:opacity-50"
        >
          <RefreshCw
            size={16}
            className={loading ? "animate-spin" : ""}
          />
          Refresh Data
        </button>
      </div>

      {/* Loading State */}
      {loading && (
        <div className="rounded-xl border border-white/10 bg-[#111318] p-8 text-center text-gray-400">
          Loading business metrics...
        </div>
      )}

      {/* Error State */}
      {!loading && error && (
        <div className="rounded-xl border border-red-500/20 bg-red-500/5 p-6">
          <p className="text-sm text-red-400">
            {error}
          </p>

          <button
            onClick={fetchOverview}
            className="mt-4 rounded-lg bg-red-500/10 px-4 py-2 text-sm text-red-300 hover:bg-red-500/20"
          >
            Try Again
          </button>
        </div>
      )}

      {/* Dashboard Content */}
      {!loading && overview && !error && (
        <>
          {/* KPI Cards */}
          <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-3">
            {metrics.map((metric) => (
              <StatCard
                key={metric.title}
                {...metric}
              />
            ))}
          </div>

          {/* Country Sales Chart */}
          <CountrySalesChart data={countries} />

          {/* RetailMind Intelligence */}
          <div className="rounded-xl border border-white/10 bg-[#111318] p-6">
            <h2 className="text-lg font-semibold text-white">
              RetailMind Intelligence
            </h2>

            <p className="mt-2 text-sm leading-6 text-gray-400">
              Your retail intelligence platform combines historical sales
              analytics, customer segmentation, demand forecasting,
              inventory recommendations, and a GenAI-powered business
              assistant to support data-driven decisions.
            </p>

            <div className="mt-5 flex flex-wrap gap-2">
              {[
                "Sales Analytics",
                "Customer Intelligence",
                "Demand Forecasting",
                "Inventory Optimization",
                "GenAI Assistant",
              ].map((item) => (
                <span
                  key={item}
                  className="rounded-full border border-blue-500/20 bg-blue-500/10 px-3 py-1.5 text-xs text-blue-300"
                >
                  {item}
                </span>
              ))}
            </div>
          </div>
        </>
      )}

    </div>
  );
}
