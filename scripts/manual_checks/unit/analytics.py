
from src.retailmind.genai.analytics_engine import RetailAnalytics

analytics = RetailAnalytics()

print("\n========== BUSINESS OVERVIEW ==========")
print(analytics.business_overview())

print("\n========== TOP 5 COUNTRIES ==========")
print(analytics.country_performance(5))

print("\n========== TOP 5 PRODUCTS ==========")
print(analytics.top_products(5))

print("\n========== TOP 5 CUSTOMERS ==========")
print(analytics.top_customers(5))

print("\n========== CUSTOMER SEGMENTS ==========")
print(analytics.customer_segment_performance())
