# Tokopedia API: 17 endpoints with pricing and code examples

Call 17 Tokopedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Tokopedia in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Tokopedia%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`tokopedia/categories`](../models/tokopedia/categories.md) | List Tokopedia top-level and second-level product categories, optionally filtered by keyword or parent category identifier. | from $0.0045 per run, depending on parameters |
| [`tokopedia/category-products`](../models/tokopedia/category-products.md) | List products in a Tokopedia category with options to filter by price, condition, store tier, and rating. | from $0.007188 per run, depending on parameters |
| [`tokopedia/deals`](../models/tokopedia/deals.md) | List discounted products and active promotions from Tokopedia's daily deals showcase by category. | from $0.007188 per run, depending on parameters |
| [`tokopedia/product-detail`](../models/tokopedia/product-detail.md) | Look up full product data from a Tokopedia product URL, including pricing, description text, stock, review metrics, and shop information. | from $0.001 per run, depending on parameters |
| [`tokopedia/product-rating-summary`](../models/tokopedia/product-rating-summary.md) | Get aggregate rating scores and review distributions for a Tokopedia item using its product identifier. The response includes star… | from $0.004041 per run, depending on parameters |
| [`tokopedia/related-products`](../models/tokopedia/related-products.md) | Retrieve recommended and similar items displayed on a Tokopedia product listing using a product ID. | from $0.004313 per run, depending on parameters |
| [`tokopedia/reviews`](../models/tokopedia/reviews.md) | List buyer reviews, rating scores, review media, and variant tags for a Tokopedia listing using its product ID. | from $0.007791 per run, depending on parameters |
| [`tokopedia/search`](../models/tokopedia/search.md) | Search for products on Tokopedia by keyword with price filters and sorting options. | from $0.013188 per run, depending on parameters |
| [`tokopedia/search-suggestions`](../models/tokopedia/search-suggestions.md) | Get autocomplete search suggestions, categories, and store recommendations matching a partial search query on Tokopedia. | from $0.0045 per run, depending on parameters |
| [`tokopedia/shop-info`](../models/tokopedia/shop-info.md) | Retrieve profile details, follower counts, verification badges, and listing counts for a Tokopedia merchant using a store domain, URL, or… | from $0.002146 per run, depending on parameters |
| [`tokopedia/shop-products`](../models/tokopedia/shop-products.md) | List products on sale from a Tokopedia merchant store with pricing, ratings, and platform sales counts. Filter by keyword or shelf… | from $0.013188 per run, depending on parameters |
| [`tokopedia/shop-rating-summary`](../models/tokopedia/shop-rating-summary.md) | Look up the rating score, total review counts, and star-level distribution for a Tokopedia store using its domain, URL, or ID. | from $0.002146 per run, depending on parameters |
| [`tokopedia/shop-reviews`](../models/tokopedia/shop-reviews.md) | List customer reviews across all products sold by a Tokopedia store, with optional filters for ratings, topics, and media. | from $0.006478 per run, depending on parameters |
| [`tokopedia/shop-search`](../models/tokopedia/shop-search.md) | Search Tokopedia stores by keyword to retrieve merchant metadata, verification badges, locations, and catalog preview products. | from $0.003583 per run, depending on parameters |
| [`tokopedia/shop-showcases`](../models/tokopedia/shop-showcases.md) | List product shelves and showcases configured by a Tokopedia store using its domain, URL, or store ID. | from $0.0045 per run, depending on parameters |
| [`tokopedia/trending-keywords`](../models/tokopedia/trending-keywords.md) | List current trending search terms on Tokopedia in rank order with associated search URLs and image links. Takes no required parameters,… | from $0.0045 per run, depending on parameters |
| [`tokopedia/variants`](../models/tokopedia/variants.md) | Get variant groups, SKU inventory levels, and pricing details for a specific Tokopedia item using its product ID. | from $0.001 per run, depending on parameters |

## Quick start

[Preview `tokopedia/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tokopedia%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/categories"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
