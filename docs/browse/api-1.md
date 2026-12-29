# SandBase data APIs · `1688/category/info` to `alibaba-com/search`

Page 1 of 30 · [All api ranges](../INDEX.md#api) · [Next page](api-2.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`1688/category/info`](../models/1688/category/info.md) | 0.014286 / call | sync | Get a 1688 category and its child categories by category ID, or the root categories when no ID is given. |
| [`1688/category/items`](../models/1688/category/items.md) | 0.014286 / call | sync | List 1688 wholesale products in a category with output language, sort, price, dropshipping and factory filters. |
| [`1688/crossborder-products`](../models/1688/crossborder-products.md) | example: 0.019791 | sync | List cross-border wholesale products from 1688 with prices, minimum order quantities, and supplier metrics. Filter… |
| [`1688/crossborder-recommend-products`](../models/1688/crossborder-recommend-products.md) | example: 0.045 | sync | Retrieve cross-border product recommendation feeds from 1688 with pricing, minimum order quantities, and store metrics… |
| [`1688/custom-made-categories`](../models/1688/custom-made-categories.md) | example: 0.0045 | sync | List top-level product categories for custom-made goods on 1688. Takes an optional limit parameter to restrict the… |
| [`1688/custom-made-products`](../models/1688/custom-made-products.md) | example: 0.006708 | sync | List made-to-order factory items from 1688 by tab and category. Returns pricing in CNY, minimum order quantities,… |
| [`1688/dropship-filters`](../models/1688/dropship-filters.md) | example: 0.0045 | sync | Lists the available product category hierarchies, range boundaries, sorting options, and tag filters for 1688 dropship… |
| [`1688/dropship-products`](../models/1688/dropship-products.md) | example: 0.045 | sync | Search and list dropshipping products on 1688 by keyword or category ID with recent sales volume, fulfillment rates,… |
| [`1688/enterprise-mall-categories`](../models/1688/enterprise-mall-categories.md) | example: 0.0045 | sync | List the full category tree for the 1688 enterprise procurement mall in a single call. An optional limit parameter can… |
| [`1688/enterprise-mall-products`](../models/1688/enterprise-mall-products.md) | example: 0.045 | sync | List products from the 1688 enterprise procurement mall for a specific category or across all categories. |
| [`1688/expert-choice-categories`](../models/1688/expert-choice-categories.md) | example: 0.0045 | sync | List the full category tree for 1688 expert choice items, including category levels and parent associations. Accepts… |
| [`1688/expert-choice-products`](../models/1688/expert-choice-products.md) | example: 0.045 | sync | List curated expert choice products from 1688 by category or overall channel selection. Supports filtering by brand,… |
| [`1688/factory-products`](../models/1688/factory-products.md) | example: 0.007603 | sync | List product catalog items for a specific 1688 factory or seller using their member ID. Returns prices in CNY,… |
| [`1688/factory-profile`](../models/1688/factory-profile.md) | example: 0.001917 | sync | Retrieve comprehensive factory information for a 1688 seller using their member ID. Returns business registration,… |
| [`1688/factory-reviews`](../models/1688/factory-reviews.md) | example: 0.025001 | sync | List customer reviews across all products of a 1688 factory or shop by seller member ID. |
| [`1688/flash-sample-products`](../models/1688/flash-sample-products.md) | example: 0.045 | sync | List 1688 flash sample product deals with pricing, inventory levels, sale timeframes, and factory rankings using an… |
| [`1688/gold-factories`](../models/1688/gold-factories.md) | example: 0.045 | sync | List verified 1688 gold manufacturers and their operating metrics across specific product categories or geographic… |
| [`1688/gold-factories-categories`](../models/1688/gold-factories-categories.md) | example: 0.0045 | sync | List top-level category taxonomies for gold manufacturers on 1688 with an optional row limit. |
| [`1688/item/description-images`](../models/1688/item/description-images.md) | 0.014286 / call | sync | Get the description images of a 1688 product listing by item ID, for catalog preparation and product research. |
| [`1688/item/detail`](../models/1688/item/detail.md) | 0.014286 / call | sync | Get a 1688 wholesale product by item ID: images, video, SKU options and prices, tiered pricing, minimum order, seller… |
| [`1688/item/detail-by-url`](../models/1688/item/detail-by-url.md) | 0.014286 / call | sync | Get 1688 product details from a product URL: prices by quantity, SKUs, MOQ and supplier, in the chosen language. |
| [`1688/item/reviews`](../models/1688/item/reviews.md) | 0.014286 / call | sync | Get buyer reviews for a 1688 product by item ID with pagination and default or latest sorting, for supplier and… |
| [`1688/item/shipping`](../models/1688/item/shipping.md) | 0.014286 / call | sync | Estimate domestic shipping for a 1688 product to a Chinese province, by quantity and optional total weight. |
| [`1688/product-review-overview`](../models/1688/product-review-overview.md) | example: 0.002396 | sync | Get aggregated customer review metrics, ratings, and category counts for a 1688 product using its URL or offer ID. |
| [`1688/ranked-factories`](../models/1688/ranked-factories.md) | example: 0.045 | sync | List top-ranked factories on 1688 for a designated leaf category across service, strength, popularity, or rising… |
| [`1688/ranked-factories-categories`](../models/1688/ranked-factories-categories.md) | example: 0.0045 | sync | List available factory leaderboard rankings on 1688 for a specified leaf category or retrieve platform-recommended… |
| [`1688/recommended-factories`](../models/1688/recommended-factories.md) | example: 0.045 | sync | List recommended 1688 factories by category ID or channel home picks with supplier metrics, verification tags, and… |
| [`1688/recommended-factories-filters`](../models/1688/recommended-factories-filters.md) | example: 0.0045 | sync | List available category filters and sort options for 1688 factory search endpoints. Returns filter identifiers, group… |
| [`1688/search-suggest`](../models/1688/search-suggest.md) | example: 0.007603 | sync | Get autocomplete suggestions and rankings from the 1688 search bar for a given Chinese search term. |
| [`1688/search/by-image`](../models/1688/search/by-image.md) | 0.014286 / call | sync | Find 1688 wholesale products that match an image URL, with prices, minimum order quantity and supplier info. Sort and… |
| [`1688/search/cross-border`](../models/1688/search/cross-border.md) | 0.014286 / call | sync | Search 1688 cross-border products by keyword or category with translated titles, sort and sourcing filters. |
| [`1688/search/cross-border-by-image`](../models/1688/search/cross-border-by-image.md) | 0.014286 / call | sync | Find 1688 cross-border products that match an image URL, with translated titles, sorting and sourcing filters such as… |
| [`1688/search/factories`](../models/1688/search/factories.md) | 0.014286 / call | sync | Search 1688 factories and manufacturers by keyword, sorted by default order or repurchase rate. |
| [`1688/search/items`](../models/1688/search/items.md) | 0.014286 / call | sync | Search 1688 wholesale products by keyword with price, minimum order quantity, tiered prices, sales, repurchase rate… |
| [`1688/selected-shops`](../models/1688/selected-shops.md) | example: 0.045 | sync | Retrieve ranked lists of top-performing 1688 shops within a specific leaf category based on sales, repurchases, new… |
| [`1688/selected-shops-categories`](../models/1688/selected-shops-categories.md) | example: 0.0045 | sync | List product categories available in 1688 must-buy store rankings for a specified ranking type. |
| [`1688/shop/categories`](../models/1688/shop/categories.md) | 0.014286 / call | sync | List all product categories of a 1688 shop by shop URL or seller member ID. |
| [`1688/shop/info`](../models/1688/shop/info.md) | 0.014286 / call | sync | Get 1688 shop information by shop URL or seller member ID: company, location, ratings and business type. |
| [`1688/shop/items-by-url`](../models/1688/shop/items-by-url.md) | 0.014286 / call | sync | List a 1688 shop's products from its homepage URL, with sort, page size and category filters. |
| [`1688/similar-factories`](../models/1688/similar-factories.md) | example: 0.045 | sync | List alternative 1688 manufacturing suppliers matching a target factory's product domain and capabilities. Requires… |
| [`1688/strict-selection-categories`](../models/1688/strict-selection-categories.md) | example: 0.0045 | sync | List top-level product categories from the 1688 strict selection catalog. Accepts an optional limit parameter to… |
| [`1688/strict-selection-products`](../models/1688/strict-selection-products.md) | example: 0.045 | sync | List curated strict selection products on 1688 for a designated top-level category. |
| [`1688/top-suppliers`](../models/1688/top-suppliers.md) | example: 0.045 | sync | List top-ranked 1688 sellers sitewide or filtered by category ID along with their seven-day sales volume, order… |
| [`1688/top-suppliers-categories`](../models/1688/top-suppliers-categories.md) | example: 0.0045 | sync | List the category hierarchy for 1688 top supplier rankings, including category levels, identifiers, and parent… |
| [`1688/trending-searches`](../models/1688/trending-searches.md) | example: 0.0045 | sync | List current trending search terms and their ranks from the 1688 search box. Accepts an optional limit parameter to… |
| [`1688/wholesale-products`](../models/1688/wholesale-products.md) | example: 0.007603 | sync | Search and list wholesale product picks on 1688 by keyword or category ID with sales volumes, quality scores, and… |
| [`aaa/ev-charging-prices`](../models/aaa/ev-charging-prices.md) | 0.01 / call | async | Returns national and per-state EV charging price data including cost per kWh and total charger counts for each state.… |
| [`aaa/highest-recorded-prices`](../models/aaa/highest-recorded-prices.md) | 0.01 / call | async | Returns all-time highest recorded average gas prices for a specific state or nationally. If no state_code is provided,… |
| [`aaa/lowest-metro-prices`](../models/aaa/lowest-metro-prices.md) | 0.01 / call | async | Returns metro areas within a state sorted by lowest regular gas price ascending. Useful for finding the cheapest… |
| [`aaa/lowest-state-prices`](../models/aaa/lowest-state-prices.md) | 0.01 / call | async | Returns all states sorted by lowest average regular gas price ascending. Useful for identifying the cheapest states… |
| [`aaa/metro-prices-by-state`](../models/aaa/metro-prices-by-state.md) | 0.01 / call | async | Returns gas price data for all metro/city areas within a given state, including current and historical prices… |
| [`aaa/national-average`](../models/aaa/national-average.md) | 0.02 / call | async | Returns today's AAA national average gas price for all fuel grades (Regular, Mid-Grade, Premium, Diesel) with… |
| [`aaa/news-article-detail`](../models/aaa/news-article-detail.md) | 0.01 / call | async | Returns the full content of a specific news article identified by its URL slug. The slug is obtainable from… |
| [`aaa/news-articles`](../models/aaa/news-articles.md) | 0.01 / call | async | Returns recent AAA gas price news articles with pagination support. Results include article title, publication date,… |
| [`aaa/price-change-by-metro`](../models/aaa/price-change-by-metro.md) | 0.01 / call | async | Returns price changes for all metro areas within a given state, showing the difference between current and historical… |
| [`aaa/price-change-by-state`](../models/aaa/price-change-by-state.md) | 0.02 / call | async | Returns the price change (delta) for a state between the current price and historical averages (day, week, month,… |
| [`aaa/search-news-articles`](../models/aaa/search-news-articles.md) | 0.01 / call | async | Searches the AAA gas price news archive (weekly national reports and state-specific releases going back years) by… |
| [`aaa/state-gas-prices`](../models/aaa/state-gas-prices.md) | 0.01 / call | async | Returns current average gas prices for all 50 US states plus DC across all four fuel grades (Regular, Mid-Grade,… |
| [`aaa/state-price-details`](../models/aaa/state-price-details.md) | 0.01 / call | async | Returns detailed gas price data for a specific state including current prices for all fuel grades, historical averages… |
| [`academic-data/citation-counts`](../models/academic-data/citation-counts.md) | example: 0.002396 | sync | Look up citation and reference counts for an academic work across multiple scholarly indexes using its DOI. |
| [`academic-data/data-repositories`](../models/academic-data/data-repositories.md) | example: 0.0045 | sync | List and search research data repositories by keyword across repository names and registered domains. |
| [`academic-data/journals`](../models/academic-data/journals.md) | example: 0.0045 | sync | Search academic journals by title keywords to retrieve ISSN numbers, issuing organizations, and DOI counts. |
| [`academic-data/publishers`](../models/academic-data/publishers.md) | example: 0.0045 | sync | Search scholarly organizations and presses that register DOIs by name. Returns organization names, locations, assigned… |
| [`academic-data/research-trends`](../models/academic-data/research-trends.md) | example: 0.025001 | sync | Get aggregated research volume counts grouped by year, document type, issuing organization, journal, and funder based… |
| [`academic-data/retractions`](../models/academic-data/retractions.md) | example: 0.014395 | sync | List retracted academic papers and retraction notices filtered by keyword or retraction recording dates. |
| [`accuweather/list-cities`](../models/accuweather/list-cities.md) | 0.01 / call | async | List all provinces or major administrative divisions within a country by its ISO 2-letter code. Searches across… |
| [`accuweather/search-locations`](../models/accuweather/search-locations.md) | 0.01 / call | async | Search for location keys and metadata by query string. Returns matching cities with their AccuWeather location keys,… |
| [`accuweather/weather`](../models/accuweather/weather.md) | 0.05 / call | async | Get comprehensive weather data for a city including current conditions, daily and hourly forecasts, alerts, allergens,… |
| [`advance-auto-parts/search`](../models/advance-auto-parts/search.md) | 0.01 / call | sync | Search Advance Auto Parts catalog listings by keyword, part number, or vehicle specification, returning pricing, stock… |
| [`adyntel/google-ads`](../models/adyntel/google-ads.md) | ~0.112 | sync | Read one page of Google search, image, or video ads for a company domain. |
| [`adyntel/google-keywords`](../models/adyntel/google-keywords.md) | ~0.112 | sync | Compare paid and organic keyword counts, traffic, budget, and CPC for one domain. |
| [`adyntel/linkedin-company-ads`](../models/adyntel/linkedin-company-ads.md) | ~0.112 | sync | Read one page of LinkedIn ads for a company domain or a LinkedIn page id. |
| [`adyntel/linkedin-keyword-search`](../models/adyntel/linkedin-keyword-search.md) | ~0.112 | sync | Search the LinkedIn ad library by keyword and read one page. |
| [`adyntel/meta-ads-library-advertiser`](../models/adyntel/meta-ads-library-advertiser.md) | ~0.112 | sync | Read one page of Facebook and Instagram ads for a company domain or a Facebook page. |
| [`adyntel/meta-ads-library-search`](../models/adyntel/meta-ads-library-search.md) | ~0.112 | sync | Search the Meta ad library by keyword and read one page. |
| [`adyntel/tiktok-ads-company`](../models/adyntel/tiktok-ads-company.md) | ~0.112 | sync | Read TikTok brand ads for a company domain. |
| [`agoda/property-faq`](../models/agoda/property-faq.md) | ~0.01 | sync | Quick facts and policy Q&A for a known property id. |
| [`agoda/property-reviews`](../models/agoda/property-reviews.md) | ~0.01 | sync | Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332. |
| [`agoda/property-rooms`](../models/agoda/property-rooms.md) | ~0.01 | sync | Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id. |
| [`agoda/search`](../models/agoda/search.md) | ~0.01 | sync | Compare properties for exact dates and guests; get property ids for the detail functions. |
| [`agoda/suggest`](../models/agoda/suggest.md) | ~0.01 | sync | Start here to turn a place or property name into Agoda ids. |
| [`agoda/top-destinations`](../models/agoda/top-destinations.md) | ~0.01 | sync | Discover city ids to search without a free-text query. |
| [`ahrefs/batch-analysis-batch-analysis`](../models/ahrefs/batch-analysis-batch-analysis.md) | ~0.013545 | async | Get Domain Rating, backlinks, and traffic metrics for up to 100 targets at once. |
| [`ahrefs/domain-rating`](../models/ahrefs/domain-rating.md) | 0.08 / call | sync | Return the Ahrefs Domain Rating (0-100 authority score) and Ahrefs Rank for a target domain on a given date. 4xx/5xx… |
| [`ahrefs/keywords-explorer-matching-terms`](../models/ahrefs/keywords-explorer-matching-terms.md) | ~0.01419 | async | Find keyword ideas containing seed terms, with volume and difficulty. |
| [`ahrefs/keywords-explorer-overview`](../models/ahrefs/keywords-explorer-overview.md) | ~0.02709 | async | Get volume, difficulty, traffic potential, intent, and CPC for up to 100 keywords. |
| [`ahrefs/keywords-explorer-related-terms`](../models/ahrefs/keywords-explorer-related-terms.md) | ~0.01419 | async | Find keywords related to seed terms, with volume and difficulty. |
| [`ahrefs/keywords-explorer-search-suggestions`](../models/ahrefs/keywords-explorer-search-suggestions.md) | ~0.00774 | async | Get autocomplete-style keyword suggestions for seeds, with volume and CPC. |
| [`ahrefs/keywords-explorer-volume-by-country`](../models/ahrefs/keywords-explorer-volume-by-country.md) | ~0.007095 | async | Split a keyword's search volume across countries. |
| [`ahrefs/keywords-explorer-volume-history`](../models/ahrefs/keywords-explorer-volume-history.md) | ~0.00129 | async | Track a keyword's monthly search volume over time in one country. |
| [`ahrefs/metrics`](../models/ahrefs/metrics.md) | 0.08 / call | sync | Return core Site Explorer metrics for a target domain on a given date: organic and paid keyword counts, top-3 keyword… |
| [`ahrefs/serp-overview-serp-overview`](../models/ahrefs/serp-overview-serp-overview.md) | ~0.0129 | async | Get the top organic results for a keyword with ratings, backlinks, and traffic. |
| [`ahrefs/site-explorer-ai-responses-count`](../models/ahrefs/site-explorer-ai-responses-count.md) | ~0.087075 | async | Count how often eight AI assistants cite a target in generated answers. |
| [`ahrefs/site-explorer-all-backlinks`](../models/ahrefs/site-explorer-all-backlinks.md) | ~0.00645 | async | List a target's backlinks with anchors, source ratings, and link attributes. |
| [`ahrefs/site-explorer-anchors`](../models/ahrefs/site-explorer-anchors.md) | ~0.005805 | async | Break down a target's backlinks by anchor text with referring-domain counts. |
| [`ahrefs/site-explorer-backlinks-stats`](../models/ahrefs/site-explorer-backlinks-stats.md) | ~0.00774 | async | Get a target's live and all-time backlink and referring-domain totals. |
| [`ahrefs/site-explorer-broken-backlinks`](../models/ahrefs/site-explorer-broken-backlinks.md) | ~0.005805 | async | List backlinks pointing at a target's broken (non-200) pages. |
| [`ahrefs/site-explorer-crawled-pages`](../models/ahrefs/site-explorer-crawled-pages.md) | ~0.00645 | async | List a target's pages known to the crawler with URL Rating and HTTP codes. |
| [`ahrefs/site-explorer-domain-rating`](../models/ahrefs/site-explorer-domain-rating.md) | ~0.00129 | async | Get a target's Domain Rating (0-100 link authority) and its global rank. |
| [`ahrefs/site-explorer-domain-rating-history`](../models/ahrefs/site-explorer-domain-rating-history.md) | ~0.00129 | async | Track a target's Domain Rating over time, one row per date bucket. |
| [`ahrefs/site-explorer-keywords-history`](../models/ahrefs/site-explorer-keywords-history.md) | ~0.00387 | async | Track a target's ranking keyword counts by position bucket over time. |
| [`ahrefs/site-explorer-linked-anchors-external`](../models/ahrefs/site-explorer-linked-anchors-external.md) | ~0.003225 | async | Break down a target's outbound external links by anchor text. |
| [`ahrefs/site-explorer-linked-anchors-internal`](../models/ahrefs/site-explorer-linked-anchors-internal.md) | ~0.00258 | async | Break down a target's internal links by anchor text. |
| [`ahrefs/site-explorer-linkeddomains`](../models/ahrefs/site-explorer-linkeddomains.md) | ~0.00258 | async | List domains a target links out to, with link and page counts. |
| [`ahrefs/site-explorer-metrics`](../models/ahrefs/site-explorer-metrics.md) | ~0.02838 | async | Get a target's organic and paid keywords, traffic, and cost estimates. |
| [`ahrefs/site-explorer-metrics-by-country`](../models/ahrefs/site-explorer-metrics-by-country.md) | ~0.014835 | async | Split a target's organic and paid keywords and traffic by country. |
| [`ahrefs/site-explorer-metrics-history`](../models/ahrefs/site-explorer-metrics-history.md) | ~0.013545 | async | Track a target's organic and paid traffic estimates over time. |
| [`ahrefs/site-explorer-organic-competitors`](../models/ahrefs/site-explorer-organic-competitors.md) | ~0.00903 | async | Find domains competing with a target in organic search, with keyword overlap. |
| [`ahrefs/site-explorer-organic-keywords`](../models/ahrefs/site-explorer-organic-keywords.md) | ~0.01548 | async | List keywords a target ranks for with position, volume, and traffic estimates. |
| [`ahrefs/site-explorer-outlinks-stats`](../models/ahrefs/site-explorer-outlinks-stats.md) | ~0.00258 | async | Get a target's outbound link totals: external, internal, and dofollow counts. |
| [`ahrefs/site-explorer-pages-by-backlinks`](../models/ahrefs/site-explorer-pages-by-backlinks.md) | ~0.00516 | async | List a target's pages ordered by backlink and referring-domain counts. |
| [`ahrefs/site-explorer-pages-by-internal-links`](../models/ahrefs/site-explorer-pages-by-internal-links.md) | ~0.001935 | async | List a target's pages ordered by incoming internal link counts. |
| [`ahrefs/site-explorer-pages-by-traffic`](../models/ahrefs/site-explorer-pages-by-traffic.md) | ~0.03612 | async | Bucket a target's pages into organic-traffic ranges with totals per range. |
| [`ahrefs/site-explorer-pages-history`](../models/ahrefs/site-explorer-pages-history.md) | ~0.00129 | async | Track how many of a target's pages rank in organic search over time. |
| [`ahrefs/site-explorer-paid-pages`](../models/ahrefs/site-explorer-paid-pages.md) | ~0.008385 | async | List a target's paid-search landing pages with traffic and ad counts. |
| [`ahrefs/site-explorer-refdomains`](../models/ahrefs/site-explorer-refdomains.md) | ~0.00387 | async | List domains linking to a target with Domain Rating and link counts. |
| [`ahrefs/site-explorer-refdomains-history`](../models/ahrefs/site-explorer-refdomains-history.md) | ~0.00387 | async | Track a target's referring-domain count over time. |
| [`ahrefs/site-explorer-top-pages`](../models/ahrefs/site-explorer-top-pages.md) | ~0.014835 | async | List a target's pages by estimated organic traffic and top keyword. |
| [`ahrefs/site-explorer-total-search-volume-history`](../models/ahrefs/site-explorer-total-search-volume-history.md) | ~0.007095 | async | Track total search volume of keywords a target ranks for over time. |
| [`ahrefs/site-explorer-url-rating-history`](../models/ahrefs/site-explorer-url-rating-history.md) | ~0.00129 | async | Track a target URL's rating over time, one row per date bucket. |
| [`ai-models/cloud-pricing-detail`](../models/ai-models/cloud-pricing-detail.md) | example: 0.001 | sync | Look up token rates, context limits, deprecation dates, and supported capabilities for a specific deployment using its… |
| [`ai-models/cloud-vendors`](../models/ai-models/cloud-vendors.md) | example: 0.0045 | sync | List AI cloud platforms with model counts by capability and input token cost metrics. Filter by provider keyword and… |
| [`ai-models/model-spec-detail`](../models/ai-models/model-spec-detail.md) | example: 0.001 | sync | Look up technical specifications, context limits, and supported capabilities for an individual model using its… |
| [`ai-models/model-specs`](../models/ai-models/model-specs.md) | example: 0.012 | sync | List technical specifications, supported features, and token rate parameters for artificial intelligence models across… |
| [`ai-models/model-vendors`](../models/ai-models/model-vendors.md) | example: 0.0045 | sync | List AI model providers, their API endpoints, SDK configurations, and hosted model counts using optional search terms… |
| [`airbnb/calendar`](../models/airbnb/calendar.md) | example: 0.002084 | sync | Get daily booking availability and stay restrictions for an Airbnb listing using its URL or property ID. |
| [`airbnb/host`](../models/airbnb/host.md) | example: 0.002084 | sync | Look up public host profile details, ratings, and listing references using an Airbnb host ID or user profile URL. |
| [`airbnb/property-detail`](../models/airbnb/property-detail.md) | example: 0.002084 | sync | Look up detailed listing information for an Airbnb property using its room URL or listing ID. |
| [`airbnb/reviews`](../models/airbnb/reviews.md) | examples: 0.002084–0.01042 | sync | List guest reviews, ratings, reviewer names, and timestamps for an Airbnb listing URL or property ID. |
| [`airbnb/search`](../models/airbnb/search.md) | 0.01 / call | sync | Search Airbnb stays by location and dates, with listing name, price, rating, reviews, room type, photos and coordinates. |
| [`akta/companies`](../models/akta/companies.md) | ~0.01 | async | Build a list of companies matching industry, location and funding filters. |
| [`akta/company-headcount-trends`](../models/akta/company-headcount-trends.md) | 0.125 / call | async | Get a company's employee count and growth trends by department. |
| [`akta/company-website-traffic`](../models/akta/company-website-traffic.md) | 0.075 / call | async | Get a company website's monthly visits, engagement and traffic sources. |
| [`akta/concise`](../models/akta/concise.md) | 0.15 / call | async | Get a condensed all-section company profile at a flat price. |
| [`akta/filters-list`](../models/akta/filters-list.md) | example: 0 | async | List every filter key accepted by company list generation. Free. |
| [`akta/filters-options`](../models/akta/filters-options.md) | example: 0 | async | Get the allowed values for company list filter keys. Free. |
| [`akta/markdown`](../models/akta/markdown.md) | ~0.025 | async | Get selected company profile sections as one Markdown document. |
| [`akta/news-by-id`](../models/akta/news-by-id.md) | ~0.0005 | async | Fetch complete news article records by their article ids. |
| [`alibaba-com/buying-request-detail`](../models/alibaba-com/buying-request-detail.md) | example: 0.001188 | sync | Retrieve full details for an Alibaba.com request for quotation (RFQ) using its RFQ page link or token. |
| [`alibaba-com/buying-requests`](../models/alibaba-com/buying-requests.md) | example: 0.036 | sync | List buyer requests for quotation (RFQs) from Alibaba.com filtered by keyword, country, category, and date. |
| [`alibaba-com/categories`](../models/alibaba-com/categories.md) | example: 0.0045 | sync | List Alibaba.com product categories level by level, either from the root tier or under a specified parent category… |
| [`alibaba-com/category-products`](../models/alibaba-com/category-products.md) | example: 0.039729 | sync | List products under a specific Alibaba.com category ID without using keyword queries. Filter results by price range,… |
| [`alibaba-com/customizable-products`](../models/alibaba-com/customizable-products.md) | example: 0.045 | sync | List items from the Alibaba.com Fast Customization channel with low minimum order quantities and branding options,… |
| [`alibaba-com/image-search`](../models/alibaba-com/image-search.md) | example: 0.003834 | sync | Search for visually similar Alibaba.com products using an image link or an existing product URL. |
| [`alibaba-com/product-coupons`](../models/alibaba-com/product-coupons.md) | example: 0.025001 | sync | Get active discounts and promotional vouchers listed on an Alibaba.com product page using a product ID or product URL. |
| [`alibaba-com/product-detail`](../models/alibaba-com/product-detail.md) | example: 0.001188 | sync | Retrieve comprehensive product specifications, volume tiered pricing, supplier metrics, and SKU variations using an… |
| [`alibaba-com/product-shipping`](../models/alibaba-com/product-shipping.md) | example: 0.025001 | sync | Get shipping rates, delivery times, and fulfillment methods for an Alibaba.com product delivered to a destination… |
| [`alibaba-com/related-products`](../models/alibaba-com/related-products.md) | example: 0.045 | sync | Retrieve recommended items associated with an Alibaba.com listing using a product identifier or page URL. |
| [`alibaba-com/reviews`](../models/alibaba-com/reviews.md) | example: 0.012 | sync | List buyer reviews, star ratings, and seller replies for an Alibaba.com product. Takes a numeric product identifier or… |
| [`alibaba-com/search`](../models/alibaba-com/search.md) | example: 0.002958 | sync | Search products on Alibaba.com using English keywords and optional attributes like price, minimum order quantity, or… |

Page 1 of 30 · [All api ranges](../INDEX.md#api) · [Next page](api-2.md)
