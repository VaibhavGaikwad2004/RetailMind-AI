
import api from "./api";

// Business analytics
export const getBusinessOverview = async () => {
  const response = await api.get("/api/v1/analytics/overview");
  return response.data;
};

export const getCountryPerformance = async (limit = 10) => {
  const response = await api.get("/api/v1/analytics/countries", {
    params: { limit },
  });
  return response.data;
};

// Customer intelligence
export const getCustomerSegments = async () => {
  const response = await api.get("/api/v1/customers/segments");
  return response.data;
};

export const getTopCustomers = async (limit = 10) => {
  const response = await api.get("/api/v1/customers/top", {
    params: { limit },
  });
  return response.data;
};

// Forecasting
export const getForecastingPerformance = async () => {
  const response = await api.get("/api/v1/forecasting/performance");
  return response.data;
};

// Inventory
export const getInventoryRecommendations = async () => {
  const response = await api.get("/api/v1/inventory/recommendations");
  return response.data;
};

export const getInventoryRisks = async () => {
  const response = await api.get("/api/v1/inventory/risks");
  return response.data;
};

// AI assistant
export const askRetailMind = async (question) => {
  const response = await api.post("/api/v1/assistant/ask", {
    question,
  });
  return response.data;
};
