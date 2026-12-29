# SandBase data APIs · `alibaba-com/search-suggest` to `bbb/reviews`

Page 2 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-1.md) · [Next page](api-3.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`alibaba-com/search-suggest`](../models/alibaba-com/search-suggest.md) | example: 0.0045 | sync | Get autocomplete suggestions and trending search keywords from Alibaba.com using an optional text prefix. |
| [`alibaba-com/shop-info`](../models/alibaba-com/shop-info.md) | example: 0.001437 | sync | Look up supplier profiles, factory verification badges, operational performance metrics, and product group trees for… |
| [`alibaba-com/shop-products`](../models/alibaba-com/shop-products.md) | example: 0.020729 | sync | List products listed in a specific Alibaba.com seller store using the shop subdomain or URL. Results provide product… |
| [`alibaba-com/shop-reviews`](../models/alibaba-com/shop-reviews.md) | example: 0.028791 | sync | List customer reviews left for an Alibaba.com seller across all its products using a store domain, store link, or… |
| [`alibaba-com/supplier-search`](../models/alibaba-com/supplier-search.md) | example: 0.025917 | sync | Search Alibaba.com sellers and suppliers by English product terms or company names. Returns shop profiles, ratings,… |
| [`alibaba-com/top-suppliers`](../models/alibaba-com/top-suppliers.md) | example: 0.045 | sync | List ranked Alibaba.com suppliers within a specific leaf category based on recent sales performance or buyer counts. |
| [`alibaba/b2b-price-tiers`](../models/alibaba/b2b-price-tiers.md) | ~0.01 | sync | Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product posts a ladder,… |
| [`alibaba/b2b-product`](../models/alibaba/b2b-product.md) | ~0.01 | sync | Read an Alibaba wholesale product title, MOQ, quantity unit, supplier identity and ordered original-resolution gallery… |
| [`alibaba/b2b-search`](../models/alibaba/b2b-search.md) | ~0.01 | sync | Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48… |
| [`alibaba/b2b-specifications`](../models/alibaba/b2b-specifications.md) | ~0.01 | sync | Read supplier-advertised product specifications as name/value pairs. |
| [`alibaba/b2b-supplier`](../models/alibaba/b2b-supplier.md) | ~0.01 | sync | Read the supplier summary attached to an Alibaba product: identity, country, business type, platform tenure and… |
| [`alibaba/search`](../models/alibaba/search.md) | ~0.00231 | sync | Search Alibaba by keyword and get up to 25 wholesale listings (title, price range, minimum order, and supplier) in one… |
| [`aliexpress/ratings`](../models/aliexpress/ratings.md) | example: 0.002084 | sync | Retrieve aggregate star ratings, score counts, and positive feedback percentages for an AliExpress item using its… |
| [`aliexpress/reviews`](../models/aliexpress/reviews.md) | ~0.00085 | sync | Get one page of buyer reviews for an AliExpress product by id, with rating, text, buyer country, date, bought variant… |
| [`aliexpress/search/products`](../models/aliexpress/search/products.md) | 0.014286 / call | sync | Search AliExpress products by keyword with sort, category, brand, price, locale, region and currency filters. |
| [`aliexpress/shop-info`](../models/aliexpress/shop-info.md) | example: 0.002084 | sync | Look up store profile metadata, merchant identifiers, and performance ratings using an AliExpress store ID or store URL. |
| [`aliexpress/variants`](../models/aliexpress/variants.md) | example: 0.002084 | sync | Look up SKU-level variant options, pricing, and inventory levels for an AliExpress item using its product URL or ID. |
| [`amap/cities`](../models/amap/cities.md) | ~0.01 | sync | Discover the adcode of a province or city before calling `suggest_places`, `weather`, `district` or `route_transit`. |
| [`amap/district`](../models/amap/district.md) | ~0.01 | sync | Resolve an adcode or district name to its centre and children, or fetch a district boundary. |
| [`amap/place-basic`](../models/amap/place-basic.md) | ~0.01 | sync | Validate or resolve POI ids obtained from `suggest_places`, `reverse_geocode` or a pasted amap.com/detail/{poiid} URL. |
| [`amap/reverse-geocode`](../models/amap/reverse-geocode.md) | ~0.01 | sync | Find the administrative area and city adcode of a coordinate (needed by `weather` and `route_transit`), or the nearest… |
| [`amap/route-cycling`](../models/amap/route-cycling.md) | ~0.01 | sync | Bicycle or e-bike routing inside mainland China. |
| [`amap/route-driving`](../models/amap/route-driving.md) | ~0.01 | sync | Car routing inside mainland China with live traffic. |
| [`amap/route-transit`](../models/amap/route-transit.md) | ~0.01 | sync | Bus and metro routing inside mainland China, within one city or between nearby cities. |
| [`amap/route-walking`](../models/amap/route-walking.md) | ~0.01 | sync | Pedestrian routing inside mainland China, e.g. |
| [`amap/suggest-places`](../models/amap/suggest-places.md) | ~0.01 | sync | Start here to turn a place name, address or category word into POI ids and coordinates for `place_basic`, the route… |
| [`amap/weather`](../models/amap/weather.md) | ~0.01 | sync | Weather for a city or district adcode (from `cities`, `district` or `reverse_geocode`). |
| [`amazon-br/offer`](../models/amazon-br/offer.md) | ~0.01 | sync | Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock… |
| [`amazon-br/product`](../models/amazon-br/product.md) | ~0.01 | sync | Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box… |
| [`amazon-br/review-summary`](../models/amazon-br/review-summary.md) | ~0.01 | sync | Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star… |
| [`amazon-br/search`](../models/amazon-br/search.md) | ~0.01 | sync | Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating… |
| [`amazon-de/offers`](../models/amazon-de/offers.md) | ~0.01 | sync | You need who sells and ships an ASIN and at what displayed price; the seller set depends on the delivery location… |
| [`amazon-de/product`](../models/amazon-de/product.md) | ~0.01 | sync | You have an ASIN or an amazon.de product URL and need the visible listing facts in one call. |
| [`amazon-de/search`](../models/amazon-de/search.md) | ~0.01 | sync | You need ASINs for a keyword; then call product or offers on a result. |
| [`amazon-de/suggestions`](../models/amazon-de/suggestions.md) | ~0.01 | sync | You want the storefront's own query completions for a partial keyword before searching. |
| [`amazon-de/variations`](../models/amazon-de/variations.md) | ~0.01 | sync | You need the colour/size/style siblings of an ASIN; call product on a sibling for its price and stock. |
| [`amazon-fr/product`](../models/amazon-fr/product.md) | ~0.01 | sync | You have an ASIN or an amazon.fr product URL and want the current offer, stock and delivery promise, optionally for a… |
| [`amazon-fr/search`](../models/amazon-fr/search.md) | ~0.01 | sync | Find amazon.fr products by keyword before reading one with `product`. |
| [`amazon-fr/suggestions`](../models/amazon-fr/suggestions.md) | ~0.01 | sync | Expand or correct a shopper's partial query before calling `search`. |
| [`amazon/asins`](../models/amazon/asins.md) | ~0.0033 | sync | Look up to 10 Amazon products in one call by ASIN (title, brand, price, ratings, images, and attributes) as normalized… |
| [`amazon/autocomplete`](../models/amazon/autocomplete.md) | 0.00015 / call | async | Get Amazon search box suggestions for a partial keyword, optionally for a specific Amazon domain and department. |
| [`amazon/best-sellers`](../models/amazon/best-sellers.md) | 0.014286 / call | sync | Get the Amazon Best Sellers list for a category path in a chosen marketplace country, with rank, title, price, rating… |
| [`amazon/bulk-search-volume`](../models/amazon/bulk-search-volume.md) | example: 0.017271 | sync | Look up estimated search volume for up to 20 search terms on the Amazon US store. |
| [`amazon/categories`](../models/amazon/categories.md) | example: 0.001 | sync | List one tier of the Amazon US Best Sellers category tree per request using an optional parent category identifier. |
| [`amazon/category-products`](../models/amazon/category-products.md) | 0.014286 / call | sync | Get paginated Amazon products for a numeric category node in a selected country marketplace, with configurable result… |
| [`amazon/deals`](../models/amazon/deals.md) | ~0.00085 | sync | List today's Amazon deals for one marketplace and get ASIN, title, deal price, list price, discount, deal type, badge… |
| [`amazon/fresh`](../models/amazon/fresh.md) | 0.01 / call | sync | Search Amazon Fresh grocery products for a delivery ZIP code, with title, price, unit price, rating and availability. |
| [`amazon/keyword-intersections`](../models/amazon/keyword-intersections.md) | example: 0.017271 | sync | Get shared search keywords and rank positions for 2 to 10 Amazon ASINs. Evaluates overlapping keywords from each… |
| [`amazon/offers`](../models/amazon/offers.md) | ~0.00085 | sync | List every offer for one Amazon product by ASIN or product URL, the Buy Box first and then the other sellers, and get… |
| [`amazon/pharmacy-product`](../models/amazon/pharmacy-product.md) | 0.01 / call | sync | Retrieve medication details, dosage forms, variant combinations, and supply options by ASIN. |
| [`amazon/pharmacy-search`](../models/amazon/pharmacy-search.md) | 0.01 / call | sync | Search Amazon Pharmacy for medications using keywords, category filters, and delivery zip codes. Retrieve product… |
| [`amazon/product`](../models/amazon/product.md) | 0.015 / call | async | Get an Amazon product by ASIN: title, brand, price, rating, reviews, images, variants, availability, purchase options,… |
| [`amazon/product-competitors`](../models/amazon/product-competitors.md) | example: 0.017271 | sync | Look up competing product ASINs and keyword-overlap metrics for a given Amazon US item. |
| [`amazon/product-detail`](../models/amazon/product-detail.md) | 0.014286 / call | sync | Get details for an Amazon product identified by ASIN in a selected country marketplace. Use it to look up a known… |
| [`amazon/product-stock`](../models/amazon/product-stock.md) | example: 0.008396 | sync | Look up current Buy Box inventory levels for an Amazon item using its product link or ASIN. |
| [`amazon/promotion`](../models/amazon/promotion.md) | 0.01 / call | sync | Get promotion terms, schedules, savings, and qualifying products from an Amazon promotion page using a promotion ID. |
| [`amazon/rank-overview`](../models/amazon/rank-overview.md) | example: 0.017271 | sync | Look up organic keyword ranking metrics and estimated search volume for up to 20 Amazon US product ASINs. |
| [`amazon/ranked-keywords`](../models/amazon/ranked-keywords.md) | examples: 0.42–2.1 | sync | List search keywords for which a specific Amazon product ranks using its ASIN. |
| [`amazon/ratings`](../models/amazon/ratings.md) | example: 0.025001 | sync | Look up product ratings, star distributions, and review feedback summaries for an Amazon product using its URL or ASIN. |
| [`amazon/reviews`](../models/amazon/reviews.md) | ~0.016 | sync | Pull customer reviews for any Amazon product by ASIN or URL: rating, title, text, date, and verified-buyer badge. |
| [`amazon/search`](../models/amazon/search.md) | 0.015 / call | async | Search Amazon by keyword: organic results with ASIN, title, price, old price, rating, reviews, Prime and delivery… |
| [`amazon/search-products`](../models/amazon/search-products.md) | 0.014286 / call | sync | Search Amazon marketplace products by keyword or ASIN with country, sort, condition, Prime-only, deals, and page… |
| [`amazon/seller`](../models/amazon/seller.md) | ~0.00085 | sync | Look up one Amazon seller by seller ID and get its name, star rating, positive feedback percentage, feedback counts… |
| [`amazon/seller-products`](../models/amazon/seller-products.md) | ~0.00085 | sync | List one Amazon seller's storefront by seller ID, a page at a time, and get ASIN, title, price, list price, rating,… |
| [`amazon/seller-reviews`](../models/amazon/seller-reviews.md) | example: 0.002084 | sync | List customer feedback entries and ratings for an Amazon US merchant using a seller ID. Results return newest first… |
| [`apartments-com/property`](../models/apartments-com/property.md) | 0.00015 / call | async | Get an Apartments.com rental property by URL with floor plans, rent, availability, amenities, fees, pet policy and… |
| [`apartments-com/search`](../models/apartments-com/search.md) | 0.00015 / call | async | Get rental listings from an Apartments.com search URL with property name, address, rent range, beds and listing link. |
| [`apollo/company-bulk-enrich`](../models/apollo/company-bulk-enrich.md) | example: 0.01975 | sync | Enrich up to 10 companies in one call. Body takes `domains`, an array of bare domains. |
| [`apollo/company-enrich`](../models/apollo/company-enrich.md) | 0.01975 / call | sync | Enrich one company by domain. `domain` is the only parameter and it must be the bare domain (apple.com), not a full URL. |
| [`apollo/company-job-postings`](../models/apollo/company-job-postings.md) | 0.01975 / call | sync | Live job postings for one company, by Apollo organization id. Each posting carries its title, location, posted date… |
| [`apollo/company-news-search`](../models/apollo/company-news-search.md) | 0.01975 / call | sync | News Articles Search from Apollo. Returns the official Apollo API response unchanged. |
| [`apollo/company-record`](../models/apollo/company-record.md) | 0.01975 / call | sync | The complete Apollo record for one company, by Apollo organization id (not by domain). |
| [`apollo/company-search`](../models/apollo/company-search.md) | 0.01975 / call | sync | Find companies matching criteria: name, domain, headcount, industry, location, funding stage and technologies in use. |
| [`apollo/people-match`](../models/apollo/people-match.md) | 0.01975 / call | sync | Enrich one person: give whatever identifiers you have and get back Apollo's full record for them. Send identifiers in… |
| [`apollo/people-search`](../models/apollo/people-search.md) | 0.012 / call | sync | Use the People API Search endpoint to find net new people in the Apollo database. Several filters are available to… |
| [`app-store/bulk-metrics`](../models/app-store/bulk-metrics.md) | example: 0.017271 | sync | Get keyword and ranking metrics for multiple iOS applications in the US App Store using their numeric Apple IDs. |
| [`app-store/competitors`](../models/app-store/competitors.md) | example: 0.017271 | sync | List competing iOS app IDs and keyword-overlap metrics for a specified application in the US App Store. |
| [`app-store/developer-apps`](../models/app-store/developer-apps.md) | example: 0.004791 | sync | List all iOS applications associated with a specific developer in a chosen App Store country storefront. |
| [`app-store/keyword-intersection`](../models/app-store/keyword-intersection.md) | example: 0.017271 | sync | Get shared search keywords and rank positions across multiple iOS apps in the US App Store. Takes 2 to 10 Apple app… |
| [`app-store/keywords-for-app`](../models/app-store/keywords-for-app.md) | example: 0.017271 | sync | List search keyword rankings for an iOS application in the United States App Store using its numeric app ID or store… |
| [`app-store/product`](../models/app-store/product.md) | 0.00015 / call | async | Read an iOS or Mac app's details, version history, ratings, privacy, and related apps. |
| [`app-store/reviews`](../models/app-store/reviews.md) | 0.00015 / call | async | Read Apple App Store reviews for an app in one storefront country, page by page. |
| [`app-store/search`](../models/app-store/search.md) | 0.00015 / call (free quota) | async | Search iPhone, iPad, and Mac apps or developers on the Apple App Store by storefront. |
| [`app-store/search-suggestions`](../models/app-store/search-suggestions.md) | example: 0.012 | sync | Get autocomplete search queries suggested by the App Store for a given text fragment and country. |
| [`app-store/top-chart`](../models/app-store/top-chart.md) | example: 0.004791 | sync | List top-ranking applications from the App Store by chart type, device, and category. |
| [`app-store/top-charts`](../models/app-store/top-charts.md) | 0.01 / call | sync | List top free and premium app rankings from the Apple App Store based on country, platform, and category. Filter… |
| [`apple-maps/place`](../models/apple-maps/place.md) | 0.01 / call | sync | Get an Apple Maps place by MUID with name, category, rating, address, phone, website, hours and coordinates. |
| [`apple-maps/search`](../models/apple-maps/search.md) | 0.01 / call | sync | Search places on Apple Maps by keyword and location, with name, category, rating, address, phone, hours and coordinates. |
| [`apple-maps/search-suggest`](../models/apple-maps/search-suggest.md) | example: 0.0015 | sync | Look up query completions and place recommendations for search terms on Apple Maps. |
| [`artificial-analysis/cost-per-task`](../models/artificial-analysis/cost-per-task.md) | 0.05 / call | async | Get per-model cost-per-task data from the Artificial Analysis homepage. Returns Intelligence Index score, cost per… |
| [`artificial-analysis/llm-providers-leaderboard`](../models/artificial-analysis/llm-providers-leaderboard.md) | 0.01 / call | async | Get the main LLM API Providers Leaderboard data, including all model endpoints and their performance metrics (speed,… |
| [`artificial-analysis/models-list`](../models/artificial-analysis/models-list.md) | 0.02 / call | async | Get a list of all LLM models (one row per model variant, e.g. each effort level) with slug, display name, the release… |
| [`artificial-analysis/search-models`](../models/artificial-analysis/search-models.md) | 0.01 / call | async | Search for models by name or slug. Performs client-side filtering against the full models list, matching the query… |
| [`arxiv/category-papers`](../models/arxiv/category-papers.md) | example: 0.027604 | sync | List newly submitted research papers from a specified arXiv subject category. Returns article titles, abstracts,… |
| [`arxiv/category-taxonomy`](../models/arxiv/category-taxonomy.md) | 0.03 / call | sync | Browse the full arXiv category taxonomy organized by discipline groups. Each group contains categories with their ID,… |
| [`arxiv/count-papers-by-comment`](../models/arxiv/count-papers-by-comment.md) | 0.09 / call | sync | Searches arXiv for papers matching a keyword query that were originally announced in a given calendar month and whose… |
| [`arxiv/paper`](../models/arxiv/paper.md) | 0.03 / call | sync | Fetch detailed metadata for a specific paper by its arXiv ID. Returns title, authors, abstract, categories,… |
| [`arxiv/search-papers`](../models/arxiv/search-papers.md) | 0.03 / call | sync | Full-text search over arXiv papers using keyword, author, title, and category filters combined with AND logic. |
| [`ashby/board`](../models/ashby/board.md) | ~0.01 | sync | To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings… |
| [`ashby/job`](../models/ashby/job.md) | ~0.01 | sync | When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need… |
| [`ashby/jobs`](../models/ashby/jobs.md) | ~0.01 | sync | Start here with a board slug to enumerate openings. |
| [`asos/product`](../models/asos/product.md) | ~0.0009 | sync | Fetch an ASOS product by URL from any of its 11 country stores and get title, price, brand, colour, description,… |
| [`asos/search`](../models/asos/search.md) | ~0.00085 | sync | Search ASOS by keyword in any of its 11 country stores with optional sort, price-range, and page filters and get… |
| [`ats-jobs/company-jobs`](../models/ats-jobs/company-jobs.md) | example: 0.016791 | sync | List open job postings from an employer's career site using their company name or board URL. Returns job listings with… |
| [`ats-jobs/company-stats`](../models/ats-jobs/company-stats.md) | example: 0.009 | sync | Get hiring statistics and aggregate recruitment metrics for a specific employer using their career board identifier or… |
| [`ats-jobs/compare-companies`](../models/ats-jobs/compare-companies.md) | example: 0.045 | sync | Compare hiring activity across up to eight employers by viewing open role counts, remote work ratios, salary… |
| [`ats-jobs/compensation`](../models/ats-jobs/compensation.md) | example: 0.016791 | sync | List an employer's active job postings that include salary ranges, ordered by highest compensation first. Takes a… |
| [`ats-jobs/departments`](../models/ats-jobs/departments.md) | example: 0.045 | sync | List an employer's open job positions grouped and ranked by department using their career site identifier or URL.… |
| [`ats-jobs/detect-ats`](../models/ats-jobs/detect-ats.md) | example: 0.001667 | sync | Look up which applicant tracking system an employer's career board runs on using a board name or URL. Returns matching… |
| [`ats-jobs/employers`](../models/ats-jobs/employers.md) | example: 0.0045 | sync | List well-known employers alongside their career board URLs, applicant tracking systems, industry categories, and… |
| [`ats-jobs/greenhouse-departments`](../models/ats-jobs/greenhouse-departments.md) | example: 0.0045 | sync | List the department hierarchy and open job counts for an employer on Greenhouse using company identifiers or job board… |
| [`ats-jobs/greenhouse-offices`](../models/ats-jobs/greenhouse-offices.md) | example: 0.0045 | sync | List office locations and active hiring departments for an employer using Greenhouse, ordered by open job count. |
| [`ats-jobs/hiring-leaderboard`](../models/ats-jobs/hiring-leaderboard.md) | example: 0.045 | sync | List leading employers within an industry sector ranked by active listings, remote work percentages, or recent posting… |
| [`ats-jobs/job-detail`](../models/ats-jobs/job-detail.md) | example: 0.001 | sync | Retrieve full details for a single job listing across Greenhouse, Lever, Ashby, or Workable using a job link or… |
| [`ats-jobs/keyword-counts`](../models/ats-jobs/keyword-counts.md) | example: 0.045 | sync | Count open job listings across career boards matching specific keywords, sorted by highest frequency. Takes up to 15… |
| [`ats-jobs/locations`](../models/ats-jobs/locations.md) | example: 0.045 | sync | List an employer's open job counts grouped by location in descending order using their career board identifier or link. |
| [`ats-jobs/recent-jobs`](../models/ats-jobs/recent-jobs.md) | example: 0.016791 | sync | List recently added or modified job listings across public career boards for specified companies or industry… |
| [`ats-jobs/remote-jobs`](../models/ats-jobs/remote-jobs.md) | example: 0.016791 | sync | List remote and hybrid job openings across employer career boards by industry category or specific company names. |
| [`ats-jobs/salary-benchmarks`](../models/ats-jobs/salary-benchmarks.md) | example: 0.045 | sync | List annual compensation metrics grouped by department or company from active career site listings. Filter by industry… |
| [`ats-jobs/search`](../models/ats-jobs/search.md) | example: 0.016791 | sync | Search open job listings across multiple company career sites by keyword, category, or specific employer boards.… |
| [`autozone/product`](../models/autozone/product.md) | 0.01 / call | sync | Get an AutoZone part by product ID with brand, part number, price, specifications, warranty, vehicle fitment and store… |
| [`autozone/scrape/category`](../models/autozone/scrape/category.md) | 0.012 / call | async | Extract product listings from an AutoZone category page URL with pagination and preferred-store pricing. |
| [`autozone/search`](../models/autozone/search.md) | 0.01 / call | sync | Search AutoZone auto parts by keyword, optionally for a specific vehicle and store, with part number, brand, price,… |
| [`baidu-hot-search/trending`](../models/baidu-hot-search/trending.md) | example: 0.015895 | sync | Get real-time search rankings, heat scores, brief summaries, and URLs from Baidu trending boards based on the selected… |
| [`baidu-maps/place-detail`](../models/baidu-maps/place-detail.md) | example: 0.014125 | sync | Get detailed information about a single place on Baidu Maps using its 24-character identifier or URL. |
| [`baidu-maps/search`](../models/baidu-maps/search.md) | example: 0.007209 | sync | Search Baidu Maps for businesses and locations by city and keyword. Returns names, addresses, phone numbers,… |
| [`baidu/board-by-tab`](../models/baidu/board-by-tab.md) | 0.03 / call | sync | General-purpose endpoint to retrieve any board tab (realtime, novel, movie, teleplay) with optional tag filtering.… |
| [`baidu/homepage-summary`](../models/baidu/homepage-summary.md) | 0.03 / call | sync | Fetch the main home/board overview page summary with cloud trending topics and top items for all categories (realtime,… |
| [`baidu/maps`](../models/baidu/maps.md) | 0.01 / call | sync | Search places on Baidu Maps by keyword in a city or around coordinates, with name, address, category, rating, phone… |
| [`baidu/movie-rankings`](../models/baidu/movie-rankings.md) | 0.03 / call | sync | Fetch the hot movie rankings from the Baidu Top board. Returns ranked movies with scores and available filter tags for… |
| [`baidu/news`](../models/baidu/news.md) | 0.015 / call | sync | Baidu News results for a keyword: headline, source, date, snippet and link. |
| [`baidu/novel-rankings`](../models/baidu/novel-rankings.md) | 0.03 / call | sync | Fetch the hot novel rankings from the Baidu Top board. Returns all novels currently ranked with their scores, along… |
| [`baidu/novel-rankings-by-genre`](../models/baidu/novel-rankings-by-genre.md) | 0.03 / call | sync | Fetch novel rankings filtered by genre type. Returns novels matching the specified genre along with available tags.… |
| [`baidu/realtime-hot-search`](../models/baidu/realtime-hot-search.md) | 0.03 / call | sync | Fetch the real-time hot search rankings from the Baidu Top board. Returns the current top trending search terms with… |
| [`baidu/search`](../models/baidu/search.md) | 0.01 / call | sync | Get Baidu web results for a query with organic results, answer boxes, related searches and pagination. |
| [`baidu/search-results-for-keyword`](../models/baidu/search-results-for-keyword.md) | 0.03 / call | sync | Construct a Baidu search URL for a specific hot search keyword to view related news and discussions. Does not fetch… |
| [`baidu/tv-drama-rankings`](../models/baidu/tv-drama-rankings.md) | 0.03 / call | sync | Fetch the hot TV drama rankings from the Baidu Top board. Returns ranked TV dramas with scores and available filter… |
| [`ballotpedia/ballot-measure-details`](../models/ballotpedia/ballot-measure-details.md) | ~0.01 | sync | After ballot_for_date or districts_for_coordinate, with a ballot measure id. |
| [`ballotpedia/districts-for-coordinate`](../models/ballotpedia/districts-for-coordinate.md) | ~0.01 | sync | Coordinate to district identifiers and date-specific boundaries. |
| [`ballotpedia/geocode-address`](../models/ballotpedia/geocode-address.md) | ~0.01 | sync | Start here when you have an address; every other function takes a coordinate or an id. |
| [`ballotpedia/latest`](../models/ballotpedia/latest.md) | ~0.002 | sync | Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race… |
| [`ballotpedia/officeholders-for-coordinate`](../models/ballotpedia/officeholders-for-coordinate.md) | ~0.01 | sync | Who represents this location right now. |
| [`ballotpedia/statewide-races`](../models/ballotpedia/statewide-races.md) | ~0.01 | sync | Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which… |
| [`bangumi/calendar`](../models/bangumi/calendar.md) | example: 0.045 | sync | List the current season's anime broadcasting schedule across weekdays from Bangumi with an optional count limit. |
| [`bangumi/search-subjects`](../models/bangumi/search-subjects.md) | example: 0.045 | sync | Search Bangumi subjects across anime, books, games, music, and live-action media using text keywords. Returns matched… |
| [`bangumi/subject-detail`](../models/bangumi/subject-detail.md) | example: 0.025001 | sync | Look up comprehensive metadata for a Bangumi entry using a subject link or ID. Returns titles, categories, community… |
| [`barnes-and-noble/search`](../models/barnes-and-noble/search.md) | 0.01 / call | sync | Search Barnes & Noble for books, eBooks, media, and toys using keywords, titles, authors, or ISBNs. Returns item… |
| [`bbb/complaints`](../models/bbb/complaints.md) | ~0.002 | sync | One page (10) of the public complaint history for a BBB business identified by profile URL or bbb_id + business_id:… |
| [`bbb/profile`](../models/bbb/profile.md) | ~0.002 | sync | One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter… |
| [`bbb/reviews`](../models/bbb/reviews.md) | ~0.002 | sync | One page (10) of BBB customer reviews for a business identified by profile URL or bbb_id + business_id: star rating,… |

Page 2 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-1.md) · [Next page](api-3.md)
