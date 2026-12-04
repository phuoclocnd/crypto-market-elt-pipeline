"""Khai báo nguồn CoinGecko: lấy gì, từ đâu, phân trang thế nào."""
from dlt.sources.rest_api import rest_api_source


def coingecko_source(api_key: str, vs_currency: str = "usd",
                     per_page: int = 100, max_pages: int = 5):
    return rest_api_source(
        {
            "client": {
                "base_url": "https://api.coingecko.com/api/v3/",
                "auth": {
                    "type": "api_key",
                    "name": "x-cg-demo-api-key",
                    "api_key": api_key,
                },
                "paginator": {
                    "type": "page_number",
                    "base_page": 1,
                    "page_param": "page",
                    "total_path": None,         
                    "maximum_page": max_pages,
                    "stop_after_empty_page": True,
                },
            },
            "resource_defaults": {
                "endpoint": {
                    "params": {"vs_currency": vs_currency, "per_page": per_page},
                },
            },
            "resources": [
                {"name": "coins_markets", 
                 "endpoint": {"path": "coins/markets"},
                 "columns": {
                        "current_price": {"data_type": "double"},
                        "market_cap": {"data_type": "double"},
                        "fully_diluted_valuation": {"data_type": "double"},
                        "total_volume": {"data_type": "double"},
                        "high_24h": {"data_type": "double"},
                        "low_24h": {"data_type": "double"},
                        "price_change_24h": {"data_type": "double"},
                        "price_change_percentage_24h": {"data_type": "double"},
                        "market_cap_change_24h": {"data_type": "double"},
                        "market_cap_change_percentage_24h": {"data_type": "double"},
                        "circulating_supply": {"data_type": "double"},
                        "total_supply": {"data_type": "double"},
                        "max_supply": {"data_type": "double"},
                        "ath": {"data_type": "double"},
                        "ath_change_percentage": {"data_type": "double"},
                        "atl": {"data_type": "double"},
                        "atl_change_percentage": {"data_type": "double"},
                    },
                },
            ],
        }
    )