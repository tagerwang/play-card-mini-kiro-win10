mcp配置文件：
```
{
  "mcpServers": {
    "binance": {
      "command": "py",
      "args": [
        "-m",
        "binance_mcp"
      ],
      "cwd": "D:/sandy帅帅帅/crypto-currency-main",
      "env": {
        "PYTHONPATH": "D:/sandy帅帅帅/crypto-currency-main"
      },
      "autoApprove": [
        "get_extreme_funding_rates",
        "comprehensive_analysis",
        "get_klines",
        "analyze_kline_patterns",
        "get_ticker_24h",
        "get_realtime_funding_rate",
        "search_symbols",
        "get_futures_price",
        "get_funding_rate",
        "analyze_spot_vs_futures",
        "get_alpha_tokens_list",
        "analyze_market_factors",
        "get_top_gainers_losers"
      ]
    },
    "coingecko": {
      "command": "py",
      "args": [
        "D:/sandy帅帅帅/crypto-currency-main/coingecko_mcp.py"
      ],
      "autoApprove": [
        "get_trending",
        "search_coins",
        "get_coin_data",
        "get_price"
      ]
    },
    "crypto-com": {
      "type": "http",
      "url": "https://mcp.crypto.com/market-data/mcp",
      "autoApprove": [
        "get_ticker",
        "get_tickers"
      ]
    },
    "fetch": {
      "command": "uvx",
      "args": [
        "mcp-server-fetch"
      ],
      "env": {},
      "disabled": true,
      "autoApprove": []
    }
  }
}
```