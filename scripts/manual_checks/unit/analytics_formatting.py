
from src.retailmind.genai.analytics_assistant import AnalyticsAssistant
from src.retailmind.genai.analytics_engine import RetailAnalytics


def test_top_products_formatting():

    analytics = RetailAnalytics()
    data = analytics.top_products(10)

    response = AnalyticsAssistant.format_top_products(data)

    assert "Sales value (£)" in response
    assert "Quantity sold" in response
    assert "Orders" in response

    assert "80,995" in response
    assert "1 order" in response

    assert "bulk purchase" not in response.lower()
    assert "data anomaly" not in response.lower()

    assert "historical transactions" in response.lower()

    print("PASS: Top products formatting")


def test_product_table_has_ten_products():

    analytics = RetailAnalytics()
    data = analytics.top_products(10)

    response = AnalyticsAssistant.format_top_products(data)

    product_rows = [
        line for line in response.splitlines()
        if line.startswith("|")
        and not line.startswith("|---")
        and "Rank" not in line
    ]

    assert len(product_rows) == 10

    print("PASS: Product table contains 10 products")


if __name__ == "__main__":

    test_top_products_formatting()
    test_product_table_has_ten_products()

    print("\nAll analytics formatting tests passed!")
