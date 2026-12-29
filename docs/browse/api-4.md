# SandBase data APIs · `bluesky/post` to `coingecko/exchanges-list`

Page 4 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-3.md) · [Next page](api-5.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`bluesky/post`](../models/bluesky/post.md) | ~0.0011 | sync | Get a single Bluesky post by URL - text, author handle, like, reply, and repost counts as clean JSON. |
| [`bluesky/post-likes`](../models/bluesky/post-likes.md) | ~0.00085 | sync | List user accounts that liked a specific Bluesky post using its post URL or AT URI. |
| [`bluesky/post-quotes`](../models/bluesky/post-quotes.md) | ~0.00085 | sync | List posts that quote a specific Bluesky post using its web URL or AT Protocol URI. |
| [`bluesky/post-replies`](../models/bluesky/post-replies.md) | ~0.00085 | sync | List direct replies to a Bluesky post using its URL or AT URI. Returns reply text, author details, and engagement… |
| [`bluesky/post-reposts`](../models/bluesky/post-reposts.md) | ~0.00085 | sync | List accounts that reposted a specific Bluesky post using the post URL or URI. Returns profile details including… |
| [`bluesky/post-thread`](../models/bluesky/post-thread.md) | example: 0.00225 | sync | Retrieve a Bluesky post along with its full public reply tree using a post link or AT URI. Supports limiting the total… |
| [`bluesky/profile`](../models/bluesky/profile.md) | ~0.0011 | sync | Get a Bluesky user's public profile by handle - display name, bio, follower and post counts as clean JSON. |
| [`bluesky/search`](../models/bluesky/search.md) | ~0.00282 | sync | Search public Bluesky posts by keyword, sorted by recency or engagement rank. Returns post content, author details,… |
| [`bluesky/search-people`](../models/bluesky/search-people.md) | examples: 0.002084–0.02084 | sync | Search for Bluesky user accounts matching a query term. Returns profile records with usernames, display names, bios,… |
| [`bluesky/search-users`](../models/bluesky/search-users.md) | ~0.00197 | sync | Search Bluesky user accounts by matching query terms against display names, handles, and profile bios. |
| [`bluesky/user-posts`](../models/bluesky/user-posts.md) | ~0.0011 | sync | List a Bluesky account's recent posts (text, author handle, like, reply, and repost counts) by handle as clean JSON. |
| [`bol/product`](../models/bol/product.md) | ~0.01 | sync | Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price,… |
| [`bol/search`](../models/bol/search.md) | ~0.01 | sync | Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand,… |
| [`booking/prices`](../models/booking/prices.md) | example: 0.002084 | sync | Get room rates, availability, and stay conditions for a specific Booking property across a window of calendar dates. |
| [`booking/profile`](../models/booking/profile.md) | example: 0.002084 | sync | Look up profile information, facilities, guest ratings, and location data for a single accommodation using its… |
| [`booking/reviews`](../models/booking/reviews.md) | examples: 0.002084–0.01042 | sync | List guest reviews, scores, and stay details for a specific Booking.com property using its hotel page URL. |
| [`booking/search`](../models/booking/search.md) | 0.01 / call | sync | Search Booking.com properties by destination and dates, with property name, price, rating, review score, address and… |
| [`boss-zhipin/recommend-jobs`](../models/boss-zhipin/recommend-jobs.md) | 0.03 / call | sync | Retrieve recommended and trending job listings from the BOSS直聘 homepage. |
| [`brave/ai-mode`](../models/brave/ai-mode.md) | 0.01 / call | sync | Get the AI-generated answer Brave Search shows for a query, with answer text, cited sources and location and language… |
| [`brave/images`](../models/brave/images.md) | 0.005 / call | sync | Image Search from Brave. Returns the official Brave API response unchanged. |
| [`brave/llm-context`](../models/brave/llm-context.md) | 0.005 / call | sync | LLM Context from Brave. Returns the official Brave API response unchanged. |
| [`brave/local-descriptions`](../models/brave/local-descriptions.md) | 0.005 / call | sync | POI Descriptions from Brave. Returns the official Brave API response unchanged. |
| [`brave/local-place-search`](../models/brave/local-place-search.md) | 0.005 / call | sync | Place Search from Brave. Returns the official Brave API response unchanged. |
| [`brave/local-pois`](../models/brave/local-pois.md) | 0.005 / call | sync | Local POIs from Brave. Returns the official Brave API response unchanged. |
| [`brave/news`](../models/brave/news.md) | 0.005 / call | sync | News Search from Brave. Returns the official Brave API response unchanged. |
| [`brave/videos`](../models/brave/videos.md) | 0.005 / call | sync | Video Search from Brave. Returns the official Brave API response unchanged. |
| [`brave/web`](../models/brave/web.md) | 0.005 / call | sync | Web Search from Brave. Returns the official Brave API response unchanged. |
| [`brave/web-rich`](../models/brave/web-rich.md) | 0.005 / call | sync | Rich Search from Brave. Returns the official Brave API response unchanged. |
| [`builtin/suggest-job-titles`](../models/builtin/suggest-job-titles.md) | 0.01 / call | async | Returns up to 10 autocomplete suggestions for job title searches, matching the query prefix against Built In's job… |
| [`capterra/category-products`](../models/capterra/category-products.md) | 0.01 / call | async | Retrieve products listed within a specific software category. Returns product names, numeric IDs, URL slugs, and full… |
| [`capterra/product-details`](../models/capterra/product-details.md) | 0.01 / call | async | Retrieve detailed information about a specific software product, including description, overall rating, review count,… |
| [`capterra/product-reviews`](../models/capterra/product-reviews.md) | ~0.0077 | sync | Pull Capterra software reviews for any product: overall and sub-ratings, pros and cons, reviewer job title, company… |
| [`capterra/search-software`](../models/capterra/search-software.md) | 0.01 / call | async | Search for software products by keyword. Returns matching products with name, numeric ID, URL slug, and full URL. |
| [`cargurus/get-listing`](../models/cargurus/get-listing.md) | ~0.01 | sync | After search_listings, to read the full record of one vehicle. |
| [`cargurus/list-makes`](../models/cargurus/list-makes.md) | ~0.01 | sync | To enumerate makes or find a make's id for list_models and search_listings. |
| [`cargurus/list-models`](../models/cargurus/list-models.md) | ~0.01 | sync | After list_makes or suggest_vehicles, to pick the model entity_id for search_listings or model_owner_reviews. |
| [`cargurus/model-owner-reviews`](../models/cargurus/model-owner-reviews.md) | ~0.01 | sync | Research on a model's owner satisfaction, keyed by the model_id of a search result or suggestion. |
| [`cargurus/search-listings`](../models/cargurus/search-listings.md) | ~0.01 | sync | Finding used vehicles for sale near a US ZIP code, comparing prices against CarGurus' market value, or enumerating… |
| [`cargurus/suggest-vehicles`](../models/cargurus/suggest-vehicles.md) | ~0.01 | sync | To turn a vehicle name typed by a user into the entity_id / make_model_trim_paths that search_listings and… |
| [`census/cbp`](../models/census/cbp.md) | ~0.01 | sync | Count employers and jobs in an industry for an area: 'How many plastics manufacturers (NAICS 326) are in Ohio and what… |
| [`census/datasets`](../models/census/datasets.md) | ~0.01 | sync | Search the Census Data API catalog. |
| [`census/geographies`](../models/census/geographies.md) | ~0.01 | sync | Geography resolver. |
| [`census/m3`](../models/census/m3.md) | ~0.01 | sync | Latest factory orders or durable goods numbers and their trend: 'latest durable goods new orders and the monthly… |
| [`census/manufacturing`](../models/census/manufacturing.md) | ~0.01 | sync | Size a manufacturing industry by output: 'value of shipments and value added of plastics product manufacturing in… |
| [`census/popest-get`](../models/census/popest-get.md) | ~0.01 | sync | Fetch one county (Gallatin County 30 031) or one place (Billings city, place 06550) with every estimate year. |
| [`census/popest-list`](../models/census/popest-list.md) | ~0.01 | sync | Full collection of county or sub-county population estimates (annual population, births, deaths, migration) for a… |
| [`census/popest-status`](../models/census/popest-status.md) | ~0.01 | sync | Before a collection run, to learn the current vintage and whether a PEP file changed since the last run. |
| [`census/saipe-get`](../models/census/saipe-get.md) | ~0.01 | sync | Fetch one county's poverty and median household income estimates (Gallatin County: state 30, county 031). |
| [`census/saipe-list`](../models/census/saipe-list.md) | ~0.01 | sync | Full collection of county poverty counts/rates and median household income for a year, optionally for one state. |
| [`census/saipe-status`](../models/census/saipe-status.md) | ~0.01 | sync | Before a collection run, to learn the current SAIPE year and whether the files changed. |
| [`census/variables`](../models/census/variables.md) | ~0.01 | sync | List variables of one dataset vintage. |
| [`censusdata-xyz/explore-variables`](../models/censusdata-xyz/explore-variables.md) | example: 0 | async | Discover which US Census variables exist for a topic keyword. |
| [`censusdata-xyz/query`](../models/censusdata-xyz/query.md) | 0.01 / call | async | Ask any US Census question in plain English for a state, county, city, metro area, or ZIP code. |
| [`channel3/brands`](../models/channel3/brands.md) | example: 0 | async | List top brands, optionally only those selling given categories, with cursor paging. |
| [`channel3/brands-search`](../models/channel3/brands-search.md) | example: 0 | async | Find brands by name or keyword, optionally within categories, to filter product searches. |
| [`channel3/browse`](../models/channel3/browse.md) | 0.007 / call | async | Page through products for a set of brands, retailers or categories, with offers. |
| [`channel3/categories`](../models/channel3/categories.md) | example: 0 | async | List product categories page by page, optionally only the top-level ones. |
| [`channel3/categories-search`](../models/channel3/categories-search.md) | example: 0 | async | Find product categories by keyword or meaning, to filter product searches by slug. |
| [`channel3/image-search`](../models/channel3/image-search.md) | 0.007 / call | async | Find products across retailers that match an image URL, with offers. |
| [`channel3/lookup`](../models/channel3/lookup.md) | 0.007 / call | async | Resolve a retailer product-page URL to a canonical product with offers and variants. |
| [`channel3/search`](../models/channel3/search.md) | 0.007 / call | async | Search products across retailers by text or image URL, with offers and pagination. |
| [`channel3/similar`](../models/channel3/similar.md) | 0.007 / call | async | Find products similar to a given product, in the same category, with offers. |
| [`channel3/websites`](../models/channel3/websites.md) | example: 0 | async | List top retailers, optionally only those selling given categories, with cursor paging. |
| [`channel3/websites-search`](../models/channel3/websites-search.md) | example: 0 | async | Find retailers by name or domain, optionally within categories, to filter product search. |
| [`chatgpt/search`](../models/chatgpt/search.md) | ~0.0018 | sync | Ask ChatGPT a web-grounded question and receive an answer with source citations. ChatGPT composes each answer per… |
| [`china-gov-procurement/latest-tenders`](../models/china-gov-procurement/latest-tenders.md) | example: 0.048 | sync | List recent public procurement notices across multiple categories with optional keyword, region, and government scope… |
| [`china-gov-procurement/tender-categories`](../models/china-gov-procurement/tender-categories.md) | example: 0.0045 | sync | List the procurement notice categories from China Government Procurement, including category codes and paging limits,… |
| [`china-gov-procurement/tender-detail`](../models/china-gov-procurement/tender-detail.md) | example: 0.001188 | sync | Look up Chinese government procurement notice details, including buyer information, budget amounts, and full text,… |
| [`china-gov-procurement/tenders`](../models/china-gov-procurement/tenders.md) | example: 0.024 | sync | List government procurement notices across China sorted by newest first, filtered by category, province, and keyword. |
| [`chrome-web-store/search`](../models/chrome-web-store/search.md) | 0.01 / call | sync | Search extensions and themes on the Chrome Web Store using keywords and filter parameters. Returns item metadata… |
| [`cisa-kev/aa-advisory`](../models/cisa-kev/aa-advisory.md) | ~0.01 | sync | You have an AA- alert code or a cisa.gov advisory or alert URL and need what CISA says: who is behind it, which CVEs… |
| [`cisa-kev/aa-indicators`](../models/cisa-kev/aa-indicators.md) | ~0.01 | sync | You need the IOCs (IPs, hashes, domains) or the malware and techniques of a CISA advisory for detection or enrichment. |
| [`cisa-kev/aa-latest`](../models/cisa-kev/aa-latest.md) | ~0.01 | sync | What did CISA post this week or this month: the latest joint advisories or alerts, with their CVEs. |
| [`cisa-kev/aa-search`](../models/cisa-kev/aa-search.md) | ~0.01 | sync | You need the CISA advisories about an actor, malware, CVE, sector or period, or want to turn a filtered cisa.gov… |
| [`cisa-kev/ics-advisory`](../models/cisa-kev/ics-advisory.md) | ~0.01 | sync | You have an ICSA-/ICSMA- id (ICSA-24-284-20) or a cisa.gov/news-events/ics-advisories or ics-medical-advisories URL… |
| [`cisa-kev/ics-latest`](../models/cisa-kev/ics-latest.md) | ~0.01 | sync | What did CISA post or change for industrial control systems or medical devices this week? |
| [`cisa-kev/ics-search`](../models/cisa-kev/ics-search.md) | ~0.01 | sync | Find CISA's advisories for an OT or medical vendor or product (Rockwell ControlLogix, Siemens SIMATIC, Baxter), for a… |
| [`cisa-kev/kev-lookup`](../models/cisa-kev/kev-lookup.md) | ~0.01 | sync | You have CVE ids and need to know whether they are known exploited, whether ransomware uses them, and what CISA… |
| [`cisa-kev/kev-recent`](../models/cisa-kev/kev-recent.md) | ~0.01 | sync | You need what CISA added to KEV today, this week or this month, or to answer a 'CISA adds N known exploited… |
| [`cisa-kev/kev-search`](../models/cisa-kev/kev-search.md) | ~0.01 | sync | You want every known exploited vulnerability for a vendor or product, those used by ransomware, those added or due in… |
| [`clarity-elections/get-contest-details`](../models/clarity-elections/get-contest-details.md) | 0.01 / call | sync | Where a candidate or ballot question is winning or losing inside a county or state, precinct-level margins, or which… |
| [`clarity-elections/get-results`](../models/clarity-elections/get-results.md) | 0.01 / call | sync | Election-night or canvass results for a county or state on Clarity, including down-ballot and local races (city… |
| [`clarity-elections/latest`](../models/clarity-elections/latest.md) | ~0.002 | sync | Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate… |
| [`clarity-elections/list-elections`](../models/clarity-elections/list-elections.md) | ~0.01 | sync | Find the election id of a county's or state's election (e.g. |
| [`claude-code-docs/changelog`](../models/claude-code-docs/changelog.md) | ~0.01 | sync | To check when a Claude Code feature, flag or fix shipped, or what changed since a given version. |
| [`claude-code-docs/config-reference`](../models/claude-code-docs/config-reference.md) | ~0.01 | sync | To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read… |
| [`claude-code-docs/get-page`](../models/claude-code-docs/get-page.md) | ~0.01 | sync | To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless… |
| [`claude-code-docs/list-pages`](../models/claude-code-docs/list-pages.md) | ~0.01 | sync | To discover every Claude Code docs page, or the pages of one area such as Agent SDK, Plugins or Configuration, before… |
| [`claude-code-docs/search-docs`](../models/claude-code-docs/search-docs.md) | ~0.01 | sync | To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode,… |
| [`claude-com/get-page`](../models/claude-com/get-page.md) | ~0.01 | sync | To read a claude.com page an agent was given or found: a customer story, an announcement article, a product page such… |
| [`claude-com/get-pricing`](../models/claude-com/get-pricing.md) | ~0.01 | sync | To answer what a Claude plan costs, what each plan includes, how Team seats are priced, or what a Claude model costs… |
| [`claude-com/list-customers`](../models/claude-com/list-customers.md) | ~0.01 | sync | To find which companies use Claude for an industry, product or region (case studies), then read a story with get_page. |
| [`claude-com/list-marketplace`](../models/claude-com/list-marketplace.md) | ~0.01 | sync | To find which connectors or plugins exist for a tool or task (for example a CRM, Google Drive or code review), who… |
| [`claude-com/search-docs`](../models/claude-com/search-docs.md) | ~0.01 | sync | To find which claude.com help page covers a claude.ai feature or admin task, then read it with get_page using the… |
| [`claude-com/search-resources`](../models/claude-com/search-resources.md) | ~0.01 | sync | To find Claude announcements, best-practice articles, guides, webinars or videos about a topic or product, with dates,… |
| [`claude-help/get-article`](../models/claude-help/get-article.md) | ~0.01 | sync | To read a Claude Help Center article: plan and billing rules, usage and length limits, account and data controls, Team… |
| [`claude-help/list-articles`](../models/claude-help/list-articles.md) | ~0.01 | sync | To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code… |
| [`claude-help/list-collections`](../models/claude-help/list-collections.md) | ~0.01 | sync | To see how the Claude Help Center is organized (Claude, Pro and Max plans, Team and Enterprise, Claude Code, API and… |
| [`claude-help/release-notes`](../models/claude-help/release-notes.md) | ~0.01 | sync | To answer what changed in Claude and when: new features, model launches and plan changes since a date, or the latest… |
| [`claude-help/search-articles`](../models/claude-help/search-articles.md) | ~0.01 | sync | To find the Claude Help Center article that answers a question about Claude plans and what they include, billing,… |
| [`clinicaltrials/field-values`](../models/clinicaltrials/field-values.md) | ~0.01 | sync | You need the valid values of a registry field or the distribution of a field across all studies. |
| [`clinicaltrials/search`](../models/clinicaltrials/search.md) | ~0.01 | sync | Discover NCT numbers for a topic before calling study or study_dates; list trials by sponsor, status or location. |
| [`clinicaltrials/study`](../models/clinicaltrials/study.md) | ~0.01 | sync | You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol,… |
| [`clinicaltrials/study-dates`](../models/clinicaltrials/study-dates.md) | ~0.01 | sync | You already have NCT numbers and need to know whether their start and primary completion dates are actual or… |
| [`clinicaltrials/suggest`](../models/clinicaltrials/suggest.md) | ~0.01 | sync | Normalize a drug, condition, sponsor or facility name to the spelling the registry uses before searching. |
| [`cloudsway/search`](../models/cloudsway/search.md) | 0.005 / call | sync | Web search API for AI agents with topic focus (news, academic, company, finance and more), country, date range and… |
| [`clutch/company-locations`](../models/clutch/company-locations.md) | 0.01 / call | async | Get office locations for a company including addresses, phone numbers, and employee counts per location. |
| [`clutch/company-portfolio`](../models/clutch/company-portfolio.md) | 0.01 / call | async | Get portfolio items (case studies/projects) for a company. Returns project titles and associated service lines. |
| [`clutch/company-profile`](../models/clutch/company-profile.md) | 0.02 / call | async | Get detailed profile of a company by its slug. Returns company name, rating, tagline, key details (project size,… |
| [`clutch/company-reviews`](../models/clutch/company-reviews.md) | 0.01 / call | async | Get paginated reviews for a company. Returns review titles, ratings, dates, and project information (services, project… |
| [`clutch/list-categories`](../models/clutch/list-categories.md) | 0.01 / call | async | List top service categories available on Clutch.co. Returns a curated set of popular category slugs that can be used… |
| [`clutch/search-companies`](../models/clutch/search-companies.md) | 0.01 / call | async | Search for companies in a specific service category on Clutch.co. Returns a paginated list of company summaries. |
| [`cme-group/contract-specs`](../models/cme-group/contract-specs.md) | ~0.01 | sync | Use to understand a product found with product_search before reading its quotes or settlements. |
| [`cme-group/fedwatch-meetings`](../models/cme-group/fedwatch-meetings.md) | ~0.01 | sync | Start here for market-implied probabilities of the next FOMC rate decision and the list of meeting dates to pass to… |
| [`cme-group/fedwatch-probability-history`](../models/cme-group/fedwatch-probability-history.md) | ~0.01 | sync | Use for the probabilities of a specific meeting (take latest) or for how they evolved over time. |
| [`cme-group/futures-quotes`](../models/cme-group/futures-quotes.md) | ~0.01 | sync | Use for the current futures strip behind FedWatch (product 305, 30 Day Fed Funds) or any other CME futures product id… |
| [`cme-group/futures-settlements`](../models/cme-group/futures-settlements.md) | ~0.01 | sync | Use for official daily settlement prices of the Fed Funds or SOFR futures strip, or any CME futures product. |
| [`cme-group/futures-volume`](../models/cme-group/futures-volume.md) | ~0.01 | sync | Use for liquidity and positioning in the Fed Funds or SOFR futures contracts FedWatch is derived from. |
| [`cme-group/product-search`](../models/cme-group/product-search.md) | ~0.01 | sync | Start here to find the product_id for futures_quotes, futures_settlements, futures_volume and contract_specs. |
| [`cme-group/sofr-rates`](../models/cme-group/sofr-rates.md) | ~0.01 | sync | Use for the SOFR benchmark levels alongside FedWatch probabilities. |
| [`cme-group/trading-hours-holidays`](../models/cme-group/trading-hours-holidays.md) | ~0.01 | sync | To learn which dates are CME trading holidays and the asset_class_id / sub_group_id / exchange values for… |
| [`cme-group/trading-hours-search`](../models/cme-group/trading-hours-search.md) | ~0.01 | sync | To find CME products (including options, which product_search omits) and their trading hours for a date window in one… |
| [`cn-social/search`](../models/cn-social/search.md) | 0.028571 / call | sync | Search recent posts and articles across Chinese news sites, Weibo, WeChat, Zhihu, Douyin, Xiaohongshu, Bilibili and… |
| [`coinbase-exchange/get-candles`](../models/coinbase-exchange/get-candles.md) | ~0.01 | sync | Backtests and price history, e.g. |
| [`coinbase-exchange/get-currency`](../models/coinbase-exchange/get-currency.md) | ~0.01 | sync | Networks and precision of an asset before interpreting sizes or addresses. |
| [`coinbase-exchange/get-order-book`](../models/coinbase-exchange/get-order-book.md) | ~0.01 | sync | Liquidity and spread at a point in time; use `depth` to bound the payload. |
| [`coinbase-exchange/get-product`](../models/coinbase-exchange/get-product.md) | ~0.01 | sync | Validate a product id or read its tick sizes before interpreting prices and sizes. |
| [`coinbase-exchange/get-ticker`](../models/coinbase-exchange/get-ticker.md) | ~0.01 | sync | Current price and 24h range of a pair; poll it instead of the order book when you only need best bid/ask. |
| [`coinbase-exchange/get-wrapped-asset`](../models/coinbase-exchange/get-wrapped-asset.md) | ~0.01 | sync | The cbETH:ETH conversion rate, APY and circulating supply. |
| [`coinbase-exchange/list-currencies`](../models/coinbase-exchange/list-currencies.md) | ~0.01 | sync | Find a currency id, or list every online crypto or fiat currency. |
| [`coinbase-exchange/list-products`](../models/coinbase-exchange/list-products.md) | ~0.01 | sync | Find the `product_id` (e.g. |
| [`coinbase-exchange/list-trades`](../models/coinbase-exchange/list-trades.md) | ~0.01 | sync | Tick-level trade history; walk `next_after` backwards for a backfill, or poll with `before` set to the newest trade id… |
| [`coinbase-exchange/list-volume-summary`](../models/coinbase-exchange/list-volume-summary.md) | ~0.01 | sync | Rank or screen markets by volume, or check whether a pair trades on the spot book, RFQ or conversions. |
| [`coingecko/api-volume-chart`](../models/coingecko/api-volume-chart.md) | 0.008 / call | sync | Get the historical volume chart data with time in UNIX and trading volume data in BTC based on exchange's ID |
| [`coingecko/coins`](../models/coingecko/coins.md) | 0.008 / call | sync | Get all the metadata (image, websites, socials, description, contract address, etc.) and market data (price, ATH,… |
| [`coingecko/coins-categories`](../models/coingecko/coins-categories.md) | 0.008 / call | sync | Get all the coins categories with market data (market cap, volume, ...) on CoinGecko |
| [`coingecko/coins-categories-list`](../models/coingecko/coins-categories-list.md) | 0.008 / call | sync | Coins Categories List (ID Map) from CoinGecko. Returns the official CoinGecko API response unchanged. |
| [`coingecko/coins-contract`](../models/coingecko/coins-contract.md) | 0.008 / call | sync | Get all the metadata (image, websites, socials, description, contract address, etc.) and market data (price, ATH,… |
| [`coingecko/coins-contract-market-chart`](../models/coingecko/coins-contract-market-chart.md) | 0.008 / call | sync | Get the historical chart data including time in UNIX, price, market cap and 24hr volume based on asset platform and… |
| [`coingecko/coins-contract-market-chart-range`](../models/coingecko/coins-contract-market-chart-range.md) | 0.008 / call | sync | Get the historical chart data within certain time range in UNIX along with price, market cap and 24hr volume based on… |
| [`coingecko/coins-history`](../models/coingecko/coins-history.md) | 0.008 / call | sync | Get the historical data (price, market cap, 24hrs volume, ...) at a given date for a coin based on a particular coin ID |
| [`coingecko/coins-list`](../models/coingecko/coins-list.md) | 0.008 / call | sync | Get all the supported coins on CoinGecko with coins ID, name and symbol |
| [`coingecko/coins-market-chart`](../models/coingecko/coins-market-chart.md) | 0.008 / call | sync | Get the historical chart data of a coin including time in UNIX, price, market cap and 24hr volume based on particular… |
| [`coingecko/coins-market-chart-range`](../models/coingecko/coins-market-chart-range.md) | 0.008 / call | sync | Get the historical chart data of a coin within certain time range in UNIX along with price, market cap and 24hr volume… |
| [`coingecko/coins-markets`](../models/coingecko/coins-markets.md) | 0.008 / call | sync | Get all the supported coins with price, market cap, volume and market related data |
| [`coingecko/coins-ohlc`](../models/coingecko/coins-ohlc.md) | 0.008 / call | sync | Get the OHLC chart (Open, High, Low, Close) of a coin based on particular coin ID |
| [`coingecko/coins-tickers`](../models/coingecko/coins-tickers.md) | 0.008 / call | sync | Get the coin tickers on both centralized exchange (CEX) and decentralized exchange (DEX) based on a particular coin ID |
| [`coingecko/exchanges`](../models/coingecko/exchanges.md) | 0.008 / call | sync | Get all the supported exchanges with exchanges' data (ID, name, country, ...) that have active trading volumes on… |
| [`coingecko/exchanges-by-id`](../models/coingecko/exchanges-by-id.md) | 0.008 / call | sync | Get exchange's data (name, year established, country, ...), exchange volume in BTC and top 100 tickers based on… |
| [`coingecko/exchanges-list`](../models/coingecko/exchanges-list.md) | 0.008 / call | sync | Exchanges List (ID Map) from CoinGecko. Returns the official CoinGecko API response unchanged. |

Page 4 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-3.md) · [Next page](api-5.md)
