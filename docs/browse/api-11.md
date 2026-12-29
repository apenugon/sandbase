# SandBase data APIs · `financial-datasets/institutional-holdings` to `georgia-sos/get-business`

Page 11 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-10.md) · [Next page](api-12.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`financial-datasets/institutional-holdings`](../models/financial-datasets/institutional-holdings.md) | 0.02 / call | sync | 13F institutional holdings of a US stock by ticker: holder, shares, value and report period. |
| [`financial-datasets/ipos`](../models/financial-datasets/ipos.md) | 0.16 / call | sync | Recent US IPO and registration filings (S-1, F-1 and amendments) with company, form type and filing links. |
| [`financial-datasets/kpi-guidance`](../models/financial-datasets/kpi-guidance.md) | 0.02 / call | sync | Get structured forward guidance from earnings releases. Returns ranges, point estimates, and directional signals. |
| [`financial-datasets/kpi-metrics`](../models/financial-datasets/kpi-metrics.md) | 0.02 / call | sync | Get sector-specific operational KPIs for a ticker. Includes metrics like load factor, CET1 ratio, same-store sales,… |
| [`financial-datasets/kpi-non-gaap`](../models/financial-datasets/kpi-non-gaap.md) | 0.02 / call | sync | Get non-GAAP financial metrics with GAAP equivalents and key adjustments. |
| [`financial-datasets/macro-interest-rates`](../models/financial-datasets/macro-interest-rates.md) | 0.02 / call | sync | The daily policy rate of one central bank: one row per calendar day, newest first, 10 rows per page. A rate change… |
| [`financial-datasets/macro-interest-rates-snapshot`](../models/financial-datasets/macro-interest-rates-snapshot.md) | 0.02 / call | sync | The newest published policy rate of every central bank we cover, one row per bank with the date it is in effect. Pass… |
| [`financial-datasets/news`](../models/financial-datasets/news.md) | 0.02 / call | sync | Get recent news articles for a specific company or the broad market. Pass a ticker for company-specific news, or omit… |
| [`financial-datasets/prices`](../models/financial-datasets/prices.md) | 0.02 / call | sync | Get Historical Stock Prices from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/prices-snapshot`](../models/financial-datasets/prices-snapshot.md) | 0.02 / call | sync | Get the real-time price snapshot for a stock, including the current price, day change, and day change percent. |
| [`finviz/insider-trading`](../models/finviz/insider-trading.md) | 0.01 / call | async | List recent insider transactions in US stocks from Finviz with insider, relationship, transaction type, shares, price… |
| [`finviz/market-movers`](../models/finviz/market-movers.md) | 0.01 / call | async | List today's US stock market movers on Finviz such as top gainers, top losers, new highs and unusual volume, with… |
| [`finviz/news-sentiment`](../models/finviz/news-sentiment.md) | 0.01 / call | async | Get recent news headlines for a US ticker from Finviz with source, time and a sentiment score for each headline. |
| [`finviz/screener`](../models/finviz/screener.md) | 0.01 / call | async | Screen US stocks on Finviz with filter codes for valuation, performance, technicals and fundamentals, returning… |
| [`finviz/ticker-sectors`](../models/finviz/ticker-sectors.md) | 0.01 / call | async | Get the sector, industry and multi-period performance of a list of US tickers from Finviz. |
| [`firecrawl/batch/scrape`](../models/firecrawl/batch/scrape.md) | example: 0.0075 | async | Scrape multiple URLs in a single batch job. Submit a list of URLs and poll for results as each page completes. |
| [`firecrawl/crawl`](../models/firecrawl/crawl.md) | example: 0.0075 | async | Crawl an entire website starting from a URL. Discovers and scrapes all reachable pages, returning clean markdown for… |
| [`firecrawl/government-search`](../models/firecrawl/government-search.md) | ~0.001 | sync | Use first for any US government, legal, tax, court, permit, statute, regulation, grant or procurement question, before… |
| [`firecrawl/map`](../models/firecrawl/map.md) | 0.0075 / call | sync | Discovers and returns URLs found across a target website. Provide an HTTPS target address and define the maximum link… |
| [`firecrawl/maps-directions`](../models/firecrawl/maps-directions.md) | ~0.01 | sync | Routes between two addresses, place names, or coordinate pairs. |
| [`firecrawl/maps-rating-trend`](../models/firecrawl/maps-rating-trend.md) | ~0.01 | sync | Monthly rating trend for one business from its newest 60 reviews (one request): per calendar month the review count,… |
| [`firecrawl/maps-reviews`](../models/firecrawl/maps-reviews.md) | ~0.02 | sync | Public reviews (e.g. |
| [`firecrawl/maps-search`](../models/firecrawl/maps-search.md) | ~0.02 | sync | Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in… |
| [`firecrawl/research-inspect`](../models/firecrawl/research-inspect.md) | ~0.001 | sync | Read a paper's metadata and abstract without retrieving full text. |
| [`firecrawl/research-read`](../models/firecrawl/research-read.md) | ~0.001 | sync | Retrieve paper passages relevant to a question. |
| [`firecrawl/research-related`](../models/firecrawl/research-related.md) | ~0.001 | sync | Find similar work, papers citing a seed or its references, ranked for your research question. |
| [`firecrawl/research-search`](../models/firecrawl/research-search.md) | ~0.001 | sync | Find research papers, studies and preprints about a topic or research question, for a literature review or to cite the… |
| [`firecrawl/scrape`](../models/firecrawl/scrape.md) | 0.0075 / call | sync | Scrapes content from target web pages with automatic handling of JavaScript rendering. Returns extracted page data… |
| [`firecrawl/search`](../models/firecrawl/search.md) | 0.015 / call | sync | Searches the web using a text query and returns relevant pages with their titles, descriptions, and source URLs.… |
| [`firecrawl/trends-interest-by-region`](../models/firecrawl/trends-interest-by-region.md) | ~0.01 | sync | Where a term is most popular: top states, countries, metros or cities. |
| [`firecrawl/trends-interest-over-time`](../models/firecrawl/trends-interest-over-time.md) | ~0.01 | sync | Trend lines, seasonality, or comparing popularity of terms over a period. |
| [`firecrawl/trends-related-queries`](../models/firecrawl/trends-related-queries.md) | ~0.01 | sync | Keyword research: what else people search alongside a term, and what is newly rising. |
| [`firecrawl/trends-suggestions`](../models/firecrawl/trends-suggestions.md) | ~0.001 | sync | Disambiguate a term (Apple the company vs the fruit) before comparing interest. |
| [`firecrawl/trends-trending-now`](../models/firecrawl/trends-trending-now.md) | ~0.01 | sync | What people are searching for right now in a country; news and breakout topics. |
| [`fireround/companies-profile`](../models/fireround/companies-profile.md) | ~0.01 | sync | One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its… |
| [`fireround/companies-rounds`](../models/fireround/companies-rounds.md) | ~0.01 | sync | Every funding round Fireround holds for one recently funded startup, as full round records, newest first: each with… |
| [`fireround/companies-search`](../models/fireround/companies-search.md) | ~0.01 | sync | Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country),… |
| [`fireround/investors-profile`](../models/fireround/investors-profile.md) | ~0.01 | sync | One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the… |
| [`fireround/investors-search`](../models/fireround/investors-search.md) | ~0.01 | sync | Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm… |
| [`fireround/investors-top`](../models/fireround/investors-top.md) | ~0.01 | sync | Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one… |
| [`fireround/news-latest`](../models/fireround/news-latest.md) | ~0.01 | sync | The latest startup funding news: articles from press and newswires about the rounds Fireround tracks, newest first,… |
| [`fireround/rounds-search`](../models/fireround/rounds-search.md) | ~0.01 | sync | Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or… |
| [`fireround/rounds-trending`](../models/fireround/rounds-trending.md) | ~0.01 | sync | The funding rounds first seen in the last three days that are being discussed most, ranked by distinct people posting… |
| [`fiscal-ai/company-list`](../models/fiscal-ai/company-list.md) | ~0.001 | sync | Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker. |
| [`fiscal-ai/company-profile`](../models/fiscal-ai/company-profile.md) | ~0.06 | sync | Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the… |
| [`fiscal-ai/company-segments-and-kpis`](../models/fiscal-ai/company-segments-and-kpis.md) | ~0.06 | sync | Call for the numbers a business is actually run on - segment revenue, units, subscribers - which never reach the three… |
| [`fiscal-ai/company-shares-outstanding`](../models/fiscal-ai/company-shares-outstanding.md) | ~0.06 | sync | Call when a per-share figure has to be computed, or when a dual-class structure means the headline share count is… |
| [`fiscal-ai/events-calendar`](../models/fiscal-ai/events-calendar.md) | ~0.03 | sync | Call to answer who reports when. |
| [`fiscal-ai/events-ir-events`](../models/fiscal-ai/events-ir-events.md) | ~0.06 | sync | Call to find what exists for a quarter before asking for any of it - the deck, the release, the report, the transcript. |
| [`fiscal-ai/events-transcript`](../models/fiscal-ai/events-transcript.md) | ~0.06 | sync | Call for what was said on the call, attributed and timed. |
| [`fiscal-ai/filings-list`](../models/fiscal-ai/filings-list.md) | ~0.03 | sync | Call to find out what exists and when it was filed, and to get the document links. |
| [`fiscal-ai/financials-adjusted-metrics`](../models/fiscal-ai/financials-adjusted-metrics.md) | ~0.06 | sync | Call when comparing against analyst estimates or consensus, which are quoted on an adjusted basis rather than a GAAP… |
| [`fiscal-ai/financials-balance-sheet`](../models/fiscal-ai/financials-balance-sheet.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-balance-sheet-as-reported`](../models/fiscal-ai/financials-balance-sheet-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/financials-cash-flow-statement`](../models/fiscal-ai/financials-cash-flow-statement.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-cash-flow-statement-as-reported`](../models/fiscal-ai/financials-cash-flow-statement-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/financials-income-statement`](../models/fiscal-ai/financials-income-statement.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-income-statement-as-reported`](../models/fiscal-ai/financials-income-statement-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/fund-letters-companies`](../models/fiscal-ai/fund-letters-companies.md) | ~0.03 | sync | Call to find which companies professional investors are actually writing about, and how heavily, before asking what… |
| [`fiscal-ai/fund-letters-company`](../models/fiscal-ai/fund-letters-company.md) | ~0.03 | sync | Call for the qualitative case on a company as professional investors put it, with the stance and conviction attached. |
| [`fiscal-ai/fund-letters-investors`](../models/fiscal-ai/fund-letters-investors.md) | ~0.03 | sync | Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters. |
| [`fiscal-ai/fund-letters-list`](../models/fiscal-ai/fund-letters-list.md) | ~0.03 | sync | Call to see what was published in a quarter. |
| [`fiscal-ai/metrics-ratios-list`](../models/fiscal-ai/metrics-ratios-list.md) | ~0.001 | sync | Call to find a ratio id before requesting a series, and to check `hasDailyData` before asking for a daily one - not… |
| [`fiscal-ai/metrics-standardized`](../models/fiscal-ai/metrics-standardized.md) | ~0.001 | sync | Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name. |
| [`fiscal-ai/metrics-standardized-by-template`](../models/fiscal-ai/metrics-standardized-by-template.md) | ~0.001 | sync | Call rather than the full list when the template is already known - it is the only place the prose definition and the… |
| [`fiscal-ai/ownership-holders-list`](../models/fiscal-ai/ownership-holders-list.md) | ~0.001 | sync | Call to resolve an institution's name to the holder id that ownership/holder-holdings needs. |
| [`fiscal-ai/ownership-insider-holders`](../models/fiscal-ai/ownership-insider-holders.md) | ~0.03 | sync | Call for the current standing position of officers and directors, including holdings held through trusts and other… |
| [`fiscal-ai/ownership-insider-transactions`](../models/fiscal-ai/ownership-insider-transactions.md) | ~0.03 | sync | Call to see insider activity over time. |
| [`fiscal-ai/ownership-institutional-holders`](../models/fiscal-ai/ownership-institutional-holders.md) | ~0.03 | sync | Call to see who institutionally owns a company and who moved last quarter. |
| [`fiscal-ai/prices-daily`](../models/fiscal-ai/prices-daily.md) | ~0.002 | sync | Call for a daily close series. |
| [`fiscal-ai/prices-intraday`](../models/fiscal-ai/prices-intraday.md) | ~0.03 | sync | Call when the question is about movement within a session - a reaction to an announcement, say. |
| [`fiscal-ai/prices-splits`](../models/fiscal-ai/prices-splits.md) | ~0.03 | sync | Call to explain a discontinuity, or to reconcile against a price series from elsewhere that is not split-adjusted. |
| [`fiscal-ai/ratios-series`](../models/fiscal-ai/ratios-series.md) | ~0.03 | sync | Call for valuation, margin and leverage ratios already computed against the reported statements, rather than… |
| [`fiverr/search`](../models/fiverr/search.md) | ~0.036 | sync | Retrieve Fiverr gig listings from search or category URLs. Returns gig details including titles, pricing, delivery… |
| [`flickr/contact-photos`](../models/flickr/contact-photos.md) | example: 0.013416 | sync | Get recent photos uploaded by accounts that a target Flickr user follows using their NSID. Results return image URLs,… |
| [`flickr/group-discussions`](../models/flickr/group-discussions.md) | example: 0.024 | sync | List recent discussion posts from a specified Flickr group using its group NSID. |
| [`flickr/group-photos`](../models/flickr/group-photos.md) | example: 0.014395 | sync | Get the newest photos added to a Flickr group pool using the group's NSID. |
| [`flickr/multi-user-posts`](../models/flickr/multi-user-posts.md) | example: 0.013416 | sync | List recent photos from up to ten Flickr photographers in a single query. Filter results across the specified user IDs… |
| [`flickr/photo-detail`](../models/flickr/photo-detail.md) | example: 0.001 | sync | Get metadata, dimensions, direct image links, and license information for a single Flickr photo using its web URL or… |
| [`flickr/related-tags`](../models/flickr/related-tags.md) | example: 0.013416 | sync | List the most frequent co-occurring tags for a given Flickr tag based on the newest public photo uploads. Returns… |
| [`flickr/search`](../models/flickr/search.md) | examples: 0.036–0.18 | sync | Search Flickr photos and videos matching a query keyword. Returns media URLs, titles, author details, and timestamp… |
| [`flickr/tag`](../models/flickr/tag.md) | example: 0.014395 | sync | Retrieve the latest public photos matching one or more tags on Flickr. Accepts up to ten comma-separated tags and an… |
| [`flickr/user-favorites`](../models/flickr/user-favorites.md) | example: 0.014395 | sync | List up to 20 of the most recently favorited photos for a specified Flickr user account. |
| [`flickr/user-posts`](../models/flickr/user-posts.md) | examples: 0.036–0.18 | sync | List uploaded photos and videos for a target Flickr account using its internal NSID. |
| [`flightradar24/flights`](../models/flightradar24/flights.md) | 0.01 / call | sync | Get live flights from Flightradar24 by airport, flight number, airline, aircraft type or map bounds, with position,… |
| [`flipkart/product`](../models/flipkart/product.md) | 0.01 / call | sync | Get detailed product specifications, pricing, stock status, seller ratings, and bank offers from Flipkart using a… |
| [`flipkart/search`](../models/flipkart/search.md) | 0.01 / call | sync | Search Flipkart product listings and retrieve prices, ratings, discounts, and item details. Accepts search keywords or… |
| [`flipp/get-flyer`](../models/flipp/get-flyer.md) | ~0.01 | sync | Reading a retailer's weekly ad item by item. |
| [`flipp/list-flyers`](../models/flipp/list-flyers.md) | ~0.01 | sync | Finding which retailers post a weekly ad near a location, or a flyer id for get_flyer. |
| [`flipp/search-deals`](../models/flipp/search-deals.md) | ~0.01 | sync | Comparing who has an item on sale this week near a location, or finding coupons for a brand. |
| [`foreplay/ad-search`](../models/foreplay/ad-search.md) | ~0.0525 | sync | Search the Foreplay library of live and past social ads from Facebook, Instagram, TikTok, YouTube and more by keyword,… |
| [`foreplay/brand-ads`](../models/foreplay/brand-ads.md) | ~0.0525 | sync | List the social ads a brand has run by Foreplay brand ID, with creative, copy, platforms, run dates and landing page,… |
| [`foreplay/brand-analytics`](../models/foreplay/brand-analytics.md) | ~0.1225 | sync | Get ad analytics for a brand by Foreplay brand ID: active and total ads, formats, platforms, launch cadence and… |
| [`foreplay/brands-by-domain`](../models/foreplay/brands-by-domain.md) | ~0.0175 | sync | Find the advertiser brands Foreplay tracks for a website domain, with brand ID, name, logo and ad counts, to use in… |
| [`forexfactory/event-detail`](../models/forexfactory/event-detail.md) | ~0.01 | sync | After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series). |
| [`forexfactory/event-graph`](../models/forexfactory/event-graph.md) | ~0.01 | sync | For charting or computing over an indicator's history; event_history gives the same releases as paged strings with… |
| [`forexfactory/event-history`](../models/forexfactory/event-history.md) | ~0.01 | sync | To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the… |
| [`forexfactory/list-events`](../models/forexfactory/list-events.md) | ~0.01 | sync | To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail,… |
| [`forexfactory/search-events`](../models/forexfactory/search-events.md) | ~0.01 | sync | To find an indicator series (e.g. |
| [`fred/category`](../models/fred/category.md) | 1e-05 / call | sync | category from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-children`](../models/fred/category-children.md) | 1e-05 / call | sync | Get Category Children from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-related`](../models/fred/category-related.md) | 1e-05 / call | sync | Get Category Related from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-related-tags`](../models/fred/category-related-tags.md) | 1e-05 / call | sync | Get Category Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-series`](../models/fred/category-series.md) | 1e-05 / call | sync | Get Category Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-tags`](../models/fred/category-tags.md) | 1e-05 / call | sync | Get Category Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-regional-data`](../models/fred/geo-regional-data.md) | 1e-05 / call | sync | GeoFRED Regional Data from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-series-data`](../models/fred/geo-series-data.md) | 1e-05 / call | sync | GeoFRED Series Data from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-series-group`](../models/fred/geo-series-group.md) | 1e-05 / call | sync | GeoFRED Series Group from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-shapes-file`](../models/fred/geo-shapes-file.md) | 1e-05 / call | sync | GeoFRED Shape Files from FRED. Returns the official FRED API response unchanged. |
| [`fred/related-tags`](../models/fred/related-tags.md) | 1e-05 / call | sync | Get Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/release`](../models/fred/release.md) | 1e-05 / call | sync | Get Release from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-dates`](../models/fred/release-dates.md) | 1e-05 / call | sync | Get Release Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-related-tags`](../models/fred/release-related-tags.md) | 1e-05 / call | sync | Get Release Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-series`](../models/fred/release-series.md) | 1e-05 / call | sync | Get Release Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-sources`](../models/fred/release-sources.md) | 1e-05 / call | sync | Get Release Sources from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-tables`](../models/fred/release-tables.md) | 1e-05 / call | sync | Get Release Tables from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-tags`](../models/fred/release-tags.md) | 1e-05 / call | sync | Get Release Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/releases`](../models/fred/releases.md) | 1e-05 / call | sync | Get Releases from FRED. Returns the official FRED API response unchanged. |
| [`fred/releases-dates`](../models/fred/releases-dates.md) | 1e-05 / call | sync | Get Releases Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/series`](../models/fred/series.md) | 1e-05 / call (free quota) | sync | Get Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-categories`](../models/fred/series-categories.md) | 1e-05 / call | sync | Get Series Categories from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-observations`](../models/fred/series-observations.md) | 1e-05 / call (free quota) | sync | Get Series Observations from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-release`](../models/fred/series-release.md) | 1e-05 / call | sync | Get Series Release from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search`](../models/fred/series-search.md) | 1e-05 / call (free quota) | sync | Search Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search-related-tags`](../models/fred/series-search-related-tags.md) | 1e-05 / call | sync | Search Series Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search-tags`](../models/fred/series-search-tags.md) | 1e-05 / call | sync | Search Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-tags`](../models/fred/series-tags.md) | 1e-05 / call | sync | Get Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-updates`](../models/fred/series-updates.md) | 1e-05 / call | sync | Get Series Updates from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-vintagedates`](../models/fred/series-vintagedates.md) | 1e-05 / call | sync | Get Series Vintage Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/source`](../models/fred/source.md) | 1e-05 / call | sync | Get Source from FRED. Returns the official FRED API response unchanged. |
| [`fred/source-releases`](../models/fred/source-releases.md) | 1e-05 / call | sync | Get Source Releases from FRED. Returns the official FRED API response unchanged. |
| [`fred/sources`](../models/fred/sources.md) | 1e-05 / call | sync | Get Sources from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags`](../models/fred/tags.md) | 1e-05 / call | sync | Get Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags-series`](../models/fred/tags-series.md) | 1e-05 / call | sync | Get Tags Series from FRED. Returns the official FRED API response unchanged. |
| [`fundable/deals`](../models/fundable/deals.md) | ~0.06 | async | Search and filter funding rounds by company, investor, and round details |
| [`fundable/industry-search`](../models/fundable/industry-search.md) | example: 0 | async | Search industries and super categories by name |
| [`fundable/location-search`](../models/fundable/location-search.md) | example: 0 | async | Search locations by name and optionally filter by type |
| [`g2/alternatives`](../models/g2/alternatives.md) | ~0.00085 | sync | List alternative software products ranked by G2 for a specified product slug or URL. |
| [`g2/categories`](../models/g2/categories.md) | 0.05 / call | async | Retrieve the full list of software categories and subcategories available on G2. Returns all categories with name,… |
| [`g2/category-products`](../models/g2/category-products.md) | 0.05 / call | async | List software products within a given G2 category. Returns products with name, slug, rating, and review count. |
| [`g2/compare`](../models/g2/compare.md) | ~0.00085 | sync | Get side-by-side comparison metrics for two software products on G2 using their slugs or page URLs. |
| [`g2/product-overview`](../models/g2/product-overview.md) | 0.01 / call | async | Retrieve product overview information for a given product slug, including name, description, rating, review count, and… |
| [`g2/product-reviews`](../models/g2/product-reviews.md) | ~0.0025 | sync | Pull G2 software reviews for any product: star rating, what reviewers like and dislike, problems solved, market… |
| [`g2/search-software`](../models/g2/search-software.md) | 0.02 / call | async | Full-text search over G2's software product catalog. Returns matching products with name, slug, rating, review count,… |
| [`g2/vendor`](../models/g2/vendor.md) | ~0.00213 | sync | Look up G2 seller profile information, overall ratings, and listed products using a vendor slug or URL. |
| [`gab/post`](../models/gab/post.md) | example: 0.002084 | sync | Get content, author information, media links, and engagement counts for an individual Gab post using its URL. |
| [`gab/profile`](../models/gab/profile.md) | example: 0.002084 | sync | Get public profile information and account statistics for a Gab user using their handle or profile URL. |
| [`gab/replies`](../models/gab/replies.md) | examples: 0.002084–0.01042 | sync | List replies to a specific Gab post using its URL. |
| [`gab/user-posts`](../models/gab/user-posts.md) | examples: 0.002084–0.01042 | sync | List timeline posts from a specific Gab user profile by username. Returns post text, timestamps, engagement metrics,… |
| [`georgia-sos/get-business`](../models/georgia-sos/get-business.md) | ~0.01 | sync | After search_businesses, with the business_id of a row, for the full registry record of one entity. |

Page 11 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-10.md) · [Next page](api-12.md)
