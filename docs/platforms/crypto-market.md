# Crypto Market API: 37 endpoints with pricing and code examples

Call 37 Crypto Market endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Crypto Market in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Crypto%20Market%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`crypto-market/bitcoin-network`](../models/crypto-market/bitcoin-network.md) | Get real-time Bitcoin network metrics including recommended transaction fees, current difficulty, hash rate, and historical difficulty… | from $0.002937 per run, depending on parameters |
| [`crypto-market/chain-tvl-history`](../models/crypto-market/chain-tvl-history.md) | Get daily historical total value locked metrics in USD for specific blockchains or across all chains combined. Provide an optional chain… | from $0.015647 per run, depending on parameters |
| [`crypto-market/defi-chains`](../models/crypto-market/defi-chains.md) | List blockchains ranked by total value locked in decentralized finance, including network identifiers and token symbols. Filter networks… | from $0.010854 per run, depending on parameters |
| [`crypto-market/defi-fees`](../models/crypto-market/defi-fees.md) | List crypto protocols ranked by user fee generation over various time horizons, with optional category and keyword filters. | from $0.035812 per run, depending on parameters |
| [`crypto-market/defi-hacks`](../models/crypto-market/defi-hacks.md) | List crypto project security exploits and hacks ordered from newest to oldest. Filter records by blockchain network name or text keyword. | from $0.060063 per run, depending on parameters |
| [`crypto-market/defi-protocols`](../models/crypto-market/defi-protocols.md) | List DeFi protocols and centralized exchanges ranked by total value locked, with filters for blockchain, category, or keyword matches. | from $0.010854 per run, depending on parameters |
| [`crypto-market/defi-yields`](../models/crypto-market/defi-yields.md) | List DeFi yield pools sorted by total value locked or APY, with options to filter by chain, project, or stablecoin assets. | from $0.010854 per run, depending on parameters |
| [`crypto-market/dex-search`](../models/crypto-market/dex-search.md) | Search decentralized exchange trading pairs across blockchains by token name, symbol, or contract address. Returns pricing, liquidity,… | from $0.007209 per run, depending on parameters |
| [`crypto-market/dex-trending`](../models/crypto-market/dex-trending.md) | List trending pools, boosted tokens, or new token profiles across decentralized exchanges. Filter by a specific blockchain network or… | from $0.007791 per run, depending on parameters |
| [`crypto-market/etf-aum-history`](../models/crypto-market/etf-aum-history.md) | Get historical assets under management for Bitcoin and Ethereum exchange-traded funds across custom time intervals. Filter records by fund… | from $0.018063 per run, depending on parameters |
| [`crypto-market/etf-list`](../models/crypto-market/etf-list.md) | List Bitcoin and Ethereum exchange-traded funds with metrics including price, assets under management, trading volume, and fees. Filter… | from $0.045 per run, depending on parameters |
| [`crypto-market/etf-net-flows`](../models/crypto-market/etf-net-flows.md) | Get historical net inflow and outflow volumes for Bitcoin and Ethereum spot ETFs filtered by asset category and time range. | from $0.018063 per run, depending on parameters |
| [`crypto-market/exchange-detail`](../models/crypto-market/exchange-detail.md) | Get detailed profile information, fee structures, launch dates, and official URLs for a specific cryptocurrency exchange using its slug. | from $0.002063 per run, depending on parameters |
| [`crypto-market/exchange-markets`](../models/crypto-market/exchange-markets.md) | List trading pairs for a specified cryptocurrency exchange along with prices, volumes, and market depth metrics. | from $0.012063 per run, depending on parameters |
| [`crypto-market/exchange-ranking`](../models/crypto-market/exchange-ranking.md) | List cryptocurrency exchanges ranked by score, 24-hour trading volume, or web traffic. Accepts an optional sort parameter and a page token… | from $0.018479 per run, depending on parameters |
| [`crypto-market/fundraising-rounds`](../models/crypto-market/fundraising-rounds.md) | List recent cryptocurrency project fundraising rounds with stage labels, amounts raised, participating investors, and category tags.… | from $0.045 per run, depending on parameters |
| [`crypto-market/global-metrics`](../models/crypto-market/global-metrics.md) | Get aggregate cryptocurrency market statistics, including total market capitalization, 24-hour trading volume, asset dominance… | from $0.002396 per run, depending on parameters |
| [`crypto-market/governance-proposals`](../models/crypto-market/governance-proposals.md) | List the latest 20 governance proposals from Snapshot, with filtering options for voting state and DAO space identifiers. | from $0.048 per run, depending on parameters |
| [`crypto-market/klines`](../models/crypto-market/klines.md) | Get historical candlestick records for trading pairs across supported cryptocurrency exchanges. Input a market symbol alongside an… | from $0.001 per run, depending on parameters |
| [`crypto-market/long-short-ratio`](../models/crypto-market/long-short-ratio.md) | Get the ratio of long versus short accounts for cryptocurrency perpetual contracts over time. Provide a coin symbol and an optional time… | from $0.003605 per run, depending on parameters |
| [`crypto-market/mindshare-ranking`](../models/crypto-market/mindshare-ranking.md) | List crypto tokens ranked by community discussion volume over a 1-hour or 24-hour window. Filter by time interval and navigate through… | from $0.045 per run, depending on parameters |
| [`crypto-market/options-summary`](../models/crypto-market/options-summary.md) | List the top 100 active cryptocurrency option contracts ranked by open interest, trading volume, or implied volatility for a specified… | from $0.012 per run, depending on parameters |
| [`crypto-market/order-book`](../models/crypto-market/order-book.md) | Get live crypto order book depth, top bid and ask quotes, and spread metrics for a chosen market across supported exchanges. | from $0.001 per run, depending on parameters |
| [`crypto-market/perp-funding`](../models/crypto-market/perp-funding.md) | List perpetual contract funding rates, open interest, and pricing across supported exchanges like Hyperliquid and OKX, filtered by… | from $0.006 per run, depending on parameters |
| [`crypto-market/rwa-tokens`](../models/crypto-market/rwa-tokens.md) | List tokens representing real-world assets ordered by market capitalization, including price, valuation metrics, and classification tags. | from $0.012063 per run, depending on parameters |
| [`crypto-market/stablecoins`](../models/crypto-market/stablecoins.md) | List stablecoins ranked by circulating supply along with peg mechanisms, current prices, and historical circulation figures. Filter… | from $0.010854 per run, depending on parameters |
| [`crypto-market/tge-status`](../models/crypto-market/tge-status.md) | Look up token generation event status and trading venues for a cryptocurrency project using a name or symbol keyword. | from $0.014395 per run, depending on parameters |
| [`crypto-market/token-chart`](../models/crypto-market/token-chart.md) | Get historical USD price points and time series data for a specified cryptocurrency or token contract. | from $0.002084 per run, depending on parameters |
| [`crypto-market/token-history`](../models/crypto-market/token-history.md) | Retrieve daily open, high, low, and close prices, trading volume, and market capitalization for a specific cryptocurrency token slug. | from $0.005105 per run, depending on parameters |
| [`crypto-market/token-holders`](../models/crypto-market/token-holders.md) | Get token holder counts, top address holdings, and supply concentration percentages for a given cryptocurrency slug. | from $0.025001 per run, depending on parameters |
| [`crypto-market/token-price`](../models/crypto-market/token-price.md) | Get current cryptocurrency token prices in USD using contract addresses or CoinGecko identifiers. The endpoint accepts up to 20… | from $0.002084 per run, depending on parameters |
| [`crypto-market/token-ranking`](../models/crypto-market/token-ranking.md) | List ranked cryptocurrency tokens sorted by market capitalization, trading volume, or price change. Filter results by specific sectors… | from $0.014395 to $0.071975 per run, depending on parameters |
| [`crypto-market/token-security`](../models/crypto-market/token-security.md) | Look up token contract security metrics, trading taxes, contract permissions, and top holder allocations by contract address and network. | from $0.001 per run, depending on parameters |
| [`crypto-market/token-supply-history`](../models/crypto-market/token-supply-history.md) | Look up daily historical token supply metrics, circulating percentages, and market valuations for a specific cryptocurrency symbol. | from $0.014395 per run, depending on parameters |
| [`crypto-market/tokenomics`](../models/crypto-market/tokenomics.md) | Get tokenomics supply metrics and token unlock schedules for cryptocurrency assets using their asset symbols. | from $0.014395 per run, depending on parameters |
| [`crypto-market/trending-tokens`](../models/crypto-market/trending-tokens.md) | List trending cryptocurrency tokens by search popularity, 24-hour gainers, or 24-hour losers using the list_type parameter. | from $0.012 per run, depending on parameters |
| [`crypto-market/whale-transfers`](../models/crypto-market/whale-transfers.md) | List recent high-value cryptocurrency transactions across blockchains without requiring request parameters. | from $0.045 per run, depending on parameters |

## Quick start

[Preview `crypto-market/bitcoin-network` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crypto-market%2Fbitcoin-network) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/bitcoin-network"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
