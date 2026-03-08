import pandas as pd
from unittest.mock import patch, Mock
from utils.extract import scrape_page, extract_data

# HTML palsu untuk testing
MOCK_HTML = """
<html>
  <body>
    <div class="collection-card">
      <h3>Test Product</h3>
      <span class="price">$99</span>
      <div class="product-details">
        <p>Rating: 4.5</p>
        <p>Colors: Red</p>
        <p>Size: M</p>
        <p>Gender: Unisex</p>
      </div>
    </div>
  </body>
</html>
"""

@patch("utils.extract.requests.get")
def test_scrape_page_returns_products(mock_get):
    # Mock response
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = MOCK_HTML
    mock_get.return_value = mock_response

    products = scrape_page(1)

    assert isinstance(products, list)
    assert len(products) == 1
    assert products[0]["Title"] == "Test Product"
    assert products[0]["Price"] == "$99"
    assert "timestamp" in products[0]


@patch("utils.extract.scrape_page")
def test_extract_data_returns_dataframe(mock_scrape):
    # Mock hasil scrape_page
    mock_scrape.return_value = [{
        "Title": "Test Product",
        "Price": "$99",
        "Rating": "Rating: 4.5",
        "Colors": "Colors: Red",
        "Size": "Size: M",
        "Gender": "Gender: Unisex",
        "timestamp": "2024-01-01T00:00:00"
    }]

    df = extract_data()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert "Title" in df.columns
    assert len(df) == 50  # karena loop page 1–50
