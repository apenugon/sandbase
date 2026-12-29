# SandBase data APIs · `zhuanzhuan/model-deals` to `zoopla/search-sold-house-prices`

Page 30 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-29.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`zhuanzhuan/model-deals`](../models/zhuanzhuan/model-deals.md) | example: 0.045 | sync | List recent completed buyer transactions for a specific device model using its model identifier. Returns transaction… |
| [`zhuanzhuan/model-reviews`](../models/zhuanzhuan/model-reviews.md) | example: 0.025001 | sync | Get buyer reviews and satisfaction ratings for a specific product model on Zhuanzhuan by model ID. |
| [`zhuanzhuan/new-arrivals`](../models/zhuanzhuan/new-arrivals.md) | example: 0.045 | sync | List newly listed secondhand merchandise across Zhuanzhuan or within a specific category, returning item details,… |
| [`zhuanzhuan/product-offers`](../models/zhuanzhuan/product-offers.md) | example: 0.045 | sync | Look up and compare active listings of the same model on Zhuanzhuan using an item identifier or link. Returns up to… |
| [`zhuanzhuan/qc-records`](../models/zhuanzhuan/qc-records.md) | example: 0.045 | sync | List recent quality check records and inspection outcomes for a specific device model using its model ID. |
| [`zhuanzhuan/recycle-deals`](../models/zhuanzhuan/recycle-deals.md) | example: 0.045 | sync | List recent trade-in transactions and seller reviews across Zhuanzhuan using pagination tokens. |
| [`zhuanzhuan/recycle-market`](../models/zhuanzhuan/recycle-market.md) | example: 0.045 | sync | List trade-in market valuations and demand metrics for device models ordered by popularity. Filter listings by… |
| [`zhuanzhuan/recycle-models`](../models/zhuanzhuan/recycle-models.md) | example: 0.045 | sync | Search Zhuanzhuan's trade-in device catalog by keyword to retrieve matching device models, identifiers, and maximum… |
| [`zhuanzhuan/recycle-price-table`](../models/zhuanzhuan/recycle-price-table.md) | example: 0.045 | sync | List trade-in valuation records for device models within a Zhuanzhuan product category. Filter by category ID or brand… |
| [`zhuanzhuan/recycle-quote`](../models/zhuanzhuan/recycle-quote.md) | example: 0.025001 | sync | Look up trade-in valuation, price trends, configuration options, and recent completed transactions for a specific… |
| [`zhuanzhuan/recycle-rankings`](../models/zhuanzhuan/recycle-rankings.md) | example: 0.045 | sync | List popular trade-in device models and price-reducing defect rankings on Zhuanzhuan by board category. |
| [`zhuanzhuan/reviews`](../models/zhuanzhuan/reviews.md) | example: 0.045 | sync | List buyer reviews for a specific Zhuanzhuan item listing using an item URL or ID. Includes review text, ratings,… |
| [`zhuanzhuan/search`](../models/zhuanzhuan/search.md) | example: 0.045 | sync | Search Zhuanzhuan's officially inspected listings by keyword, category, price range, and item condition. |
| [`zhuanzhuan/seller-info`](../models/zhuanzhuan/seller-info.md) | example: 0.009 | sync | Look up public profile metrics and account metadata for a Zhuanzhuan seller using a numeric seller ID or profile URL.… |
| [`zhuanzhuan/seller-items`](../models/zhuanzhuan/seller-items.md) | example: 0.045 | sync | List inspected items currently listed for sale by a specific Zhuanzhuan seller. Accepts a seller ID or profile URL… |
| [`zhuanzhuan/trending-searches`](../models/zhuanzhuan/trending-searches.md) | example: 0.0045 | sync | List ranked search box keywords and suggested terms for a specific Zhuanzhuan category. |
| [`zillow/agent-profile`](../models/zillow/agent-profile.md) | 0.0008 / call (free quota) | sync | Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and… |
| [`zillow/agents`](../models/zillow/agents.md) | examples: 0.002084–0.02084 | sync | Search real estate agents on Zillow by state abbreviation, with optional filters for city, brokerage, and rating.… |
| [`zillow/mortgage-rates`](../models/zillow/mortgage-rates.md) | 0.05 / call | async | Retrieve current mortgage interest rates from Zillow Home Loans. Returns rates for various loan types including… |
| [`zillow/open-houses`](../models/zillow/open-houses.md) | 0.03 / call | async | Retrieve the scheduled open houses for a property listing by its Zillow property ID (zpid), together with the… |
| [`zillow/property-details`](../models/zillow/property-details.md) | 0.0008 / call (free quota) | sync | Fetch full details for a single Zillow property listing by URL (price, facts and features, photos, and price/tax… |
| [`zillow/search`](../models/zillow/search.md) | 0.01 / call | sync | Search Zillow listings by region or map bounds with status, price, beds, baths, home type and size filters, returning… |
| [`zillow/zestimate`](../models/zillow/zestimate.md) | ~0.0008 | sync | Get a home's Zestimate and rent Zestimate from Zillow by its listing URL, along with price, facts and features,… |
| [`ziprecruiter/company-jobs`](../models/ziprecruiter/company-jobs.md) | ~0.01 | sync | After search_jobs, with the company slug from a card's company_url (e.g. |
| [`ziprecruiter/job`](../models/ziprecruiter/job.md) | ~0.01 | sync | After search_jobs or company_jobs, with a card's url. |
| [`ziprecruiter/salary`](../models/ziprecruiter/salary.md) | ~0.01 | sync | salary benchmark for a title and city; not a posting's salary (that is on the job card). |
| [`ziprecruiter/search-jobs`](../models/ziprecruiter/search-jobs.md) | ~0.01 | sync | Start here to find job detail URLs and company slugs; pass page=next_page to continue. |
| [`ziprecruiter/suggest-locations`](../models/ziprecruiter/suggest-locations.md) | ~0.01 | sync | Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. |
| [`ziprecruiter/suggest-titles`](../models/ziprecruiter/suggest-titles.md) | ~0.01 | sync | Normalize free text into a title ZipRecruiter knows before search_jobs or salary. |
| [`zoopla/property-listing-details`](../models/zoopla/property-listing-details.md) | 0.09 / call | sync | Get full details of a specific property listing by its Zoopla listing ID. Tries for-sale first, then to-rent if not… |
| [`zoopla/search-estate-agents`](../models/zoopla/search-estate-agents.md) | 0.03 / call | sync | Search for estate agents in a specific location. Returns a paginated list of agents with contact details, logo,… |
| [`zoopla/search-properties-for-sale`](../models/zoopla/search-properties-for-sale.md) | 0.09 / call | sync | Search properties for sale in a specific UK location. |
| [`zoopla/search-properties-to-rent`](../models/zoopla/search-properties-to-rent.md) | 0.03 / call | sync | Search properties to rent in a specific UK location. Returns paginated results including featured and regular rental… |
| [`zoopla/search-sold-house-prices`](../models/zoopla/search-sold-house-prices.md) | 0.06 / call | sync | Search sold house prices in a specific area. Returns paginated results with property sale history including last sale… |

Page 30 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-29.md)
