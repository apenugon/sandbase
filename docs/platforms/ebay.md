# eBay API: 7 endpoints with pricing and code examples

Call 7 eBay endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ebay/accepted-offers`](../models/ebay/accepted-offers.md) | Retrieve completed eBay sales and accepted Best Offer amounts for a search keyword. | about $0.003 per call |
| [`ebay/product`](../models/ebay/product.md) | Get an eBay product by product ID: title, price, condition, quantity sold, item specifics, media, shipping, returns and seller details. | $0.015 per call |
| [`ebay/product-reviews`](../models/ebay/product-reviews.md) | List customer reviews, rating breakdowns, and aggregate scores for an eBay catalog item using its product identifier. | about $0.00085 per call |
| [`ebay/search`](../models/ebay/search.md) | Search eBay listings by keyword with price, condition, shipping, bids, time left and seller, plus condition, format, price and location… | $0.015 per call |
| [`ebay/seller-feedback`](../models/ebay/seller-feedback.md) | Look up feedback comments, detailed seller ratings, and historical score metrics for an eBay seller by username. | about $0.00085 per call |
| [`ebay/seller-listings`](../models/ebay/seller-listings.md) | List active items offered by an eBay seller using their username, returning item details, prices, conditions, and listing formats. | about $0.00213 per call |
| [`ebay/sold-listings`](../models/ebay/sold-listings.md) | Retrieve recently sold eBay listings for any keyword with optional price-range, condition, category, sold-date, and sort filters, page by… | about $0.003 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/accepted-offers", "query": "Gibson Les Paul Standard 60s"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
