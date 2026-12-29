# SandBase data APIs · `mastodon/timeline` to `newegg/search`

Page 17 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-16.md) · [Next page](api-18.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`mastodon/timeline`](../models/mastodon/timeline.md) | examples: 0.002084–0.01042 | sync | List recent public posts from a specified Mastodon instance timeline. Accepts an instance domain, a result limit, and… |
| [`mastodon/trending`](../models/mastodon/trending.md) | examples: 0.002084–0.01042 | sync | List currently trending posts from a chosen Mastodon instance. Accepts an optional instance domain, result limit, and… |
| [`mastodon/user-posts`](../models/mastodon/user-posts.md) | examples: 0.002084–0.01042 | sync | Retrieve public status changes from a specified Mastodon account. Provide an account handle and an optional instance… |
| [`mcp-registry/mcp-spaces`](../models/mcp-registry/mcp-spaces.md) | example: 0.026979 | sync | List public Hugging Face Spaces related to Model Context Protocol (MCP) filtered by keyword and ordered by popularity,… |
| [`mcp-registry/namespace-servers`](../models/mcp-registry/namespace-servers.md) | example: 0.006958 | sync | List Model Context Protocol (MCP) servers sharing a specific reverse-domain namespace prefix. Returns server metadata,… |
| [`mcp-registry/package-servers`](../models/mcp-registry/package-servers.md) | example: 0.006958 | sync | List installable Model Context Protocol servers distributed across package managers such as npm, PyPI, and OCI. Filter… |
| [`mcp-registry/recent-servers`](../models/mcp-registry/recent-servers.md) | example: 0.006958 | sync | List Model Context Protocol servers ordered by their latest modification timestamp. Pass an optional page token to… |
| [`mcp-registry/registry-stats`](../models/mcp-registry/registry-stats.md) | example: 0.0045 | sync | Get aggregate statistics on MCP servers, including counts by transport protocol, package registry, and leading… |
| [`mcp-registry/remote-servers`](../models/mcp-registry/remote-servers.md) | example: 0.006958 | sync | List remote Model Context Protocol servers accessible via network endpoints, filtered by transport protocol or search… |
| [`mcp-registry/search`](../models/mcp-registry/search.md) | example: 0.006958 | sync | Search Model Context Protocol servers by matching a keyword against server names, titles, and descriptions. Returns… |
| [`mcp-registry/server-detail`](../models/mcp-registry/server-detail.md) | example: 0.001 | sync | Get metadata, package installation targets, repository links, and endpoint configurations for a specified MCP server. |
| [`mcp-registry/server-versions`](../models/mcp-registry/server-versions.md) | example: 0.007188 | sync | List all historical versions of a specified Model Context Protocol server in reverse chronological order using its… |
| [`mcp-registry/space-detail`](../models/mcp-registry/space-detail.md) | example: 0.001 | sync | Look up metadata and runtime status for a specific Hugging Face Space using its space identifier or URL. |
| [`medium/article-detail`](../models/medium/article-detail.md) | example: 0.002374 | sync | Retrieve full article text, metadata, author details, and engagement counts for a single Medium story using its URL or… |
| [`medium/comments`](../models/medium/comments.md) | example: 0.025001 | sync | Get up to 25 reader responses and engagement metrics for a Medium story using its URL or story ID. |
| [`medium/followers`](../models/medium/followers.md) | example: 0.009291 | sync | List accounts that follow a specified Medium author or publication using their username or profile URL. |
| [`medium/following`](../models/medium/following.md) | example: 0.009291 | sync | List the accounts that a specific Medium author follows using their username or profile link. |
| [`medium/profile`](../models/medium/profile.md) | example: 0.002374 | sync | Look up public profile details for a Medium user using their username or profile link. |
| [`medium/publication`](../models/medium/publication.md) | examples: 0.002084–0.006252 | sync | Retrieve articles from a specified Medium publication using its slug or URL. |
| [`medium/publication-info`](../models/medium/publication-info.md) | example: 0.009 | sync | Get profile and metadata for a Medium publication using its slug, URL, or custom domain. Returns details such as… |
| [`medium/publication-search`](../models/medium/publication-search.md) | example: 0.045 | sync | Search Medium publications by keyword and retrieve matching publication profiles, subscriber counts, and identifiers. |
| [`medium/related-tags`](../models/medium/related-tags.md) | example: 0.0045 | sync | List topics related to a specific Medium tag along with follower counts and post totals. |
| [`medium/search`](../models/medium/search.md) | example: 0.023876 | sync | Search Medium stories matching a keyword and retrieve article metadata including titles, excerpts, authors, and… |
| [`medium/tag`](../models/medium/tag.md) | examples: 0.002084–0.006252 | sync | List articles categorized under a specific Medium topic tag. Provide a tag slug to retrieve article titles, excerpts,… |
| [`medium/tag-info`](../models/medium/tag-info.md) | example: 0.001 | sync | Look up follower and post counts for a specific Medium topic using its tag slug or URL. |
| [`medium/tag-search`](../models/medium/tag-search.md) | example: 0.0045 | sync | Search Medium topics and tags matching a keyword query. Returns matching topic records with their follower counts,… |
| [`medium/user-posts`](../models/medium/user-posts.md) | examples: 0.002084–0.006252 | sync | List articles posted by a specific Medium user along with engagement counts and body text using their username or… |
| [`medium/user-search`](../models/medium/user-search.md) | example: 0.003708 | sync | Search for Medium authors matching a query keyword. Returns author profiles with follower counts, biographies, and… |
| [`meijer/scrape/product`](../models/meijer/scrape/product.md) | 0.01 / call | async | Extract structured data from a Meijer product page URL: price, availability and product details, optionally localized… |
| [`meituan/cities`](../models/meituan/cities.md) | example: 0.006 | sync | List all cities available on Meituan along with their IDs, geographic coordinates, pinyin, and operational status.… |
| [`meituan/city-areas`](../models/meituan/city-areas.md) | example: 0.006 | sync | List administrative districts and commercial business areas for a given Meituan city using its numeric city ID. |
| [`meituan/food-filters`](../models/meituan/food-filters.md) | example: 0.0045 | sync | Look up restaurant and food venue counts for a Meituan city broken down by district, business area, metro line, and… |
| [`meituan/must-eat-cities`](../models/meituan/must-eat-cities.md) | example: 0.0045 | sync | List all domestic and international cities featured on the current year's Meituan Must-Eat List along with their city… |
| [`meituan/must-eat-list`](../models/meituan/must-eat-list.md) | example: 0.045 | sync | List all restaurants featured on Meituan's annual Must-Eat List for a designated city using its city ID. |
| [`meituan/must-play-cities`](../models/meituan/must-play-cities.md) | example: 0.0045 | sync | List domestic and international cities featured on Meituan's annual Must-Play List of attractions, venues, and… |
| [`meituan/must-play-list`](../models/meituan/must-play-list.md) | example: 0.045 | sync | List all attractions, entertainment venues, and sights featured on the annual Must-Play list for a specified city. |
| [`meituan/shop-detail`](../models/meituan/shop-detail.md) | example: 0.025001 | sync | Retrieve profile details, locations, operational hours, ratings, vouchers, and active deals for a Meituan shop using… |
| [`meituan/shop-photos`](../models/meituan/shop-photos.md) | example: 0.025001 | sync | List photos from a Meituan merchant album by providing a shop ID or store link. |
| [`mercado-libre/search`](../models/mercado-libre/search.md) | 0.01 / call | sync | Search Mercado Libre marketplace listings to retrieve organic product results, pricing details, seller names, ratings,… |
| [`mercari/product`](../models/mercari/product.md) | ~0.0012 | sync | Get one Mercari US or Japan listing by item id or URL: title, description, price, original price, status, condition,… |
| [`mercari/search`](../models/mercari/search.md) | ~0.0012 | sync | Search active Mercari US or Japan listings for sale by keyword with optional price-range, condition, category, brand,… |
| [`mercari/sold-listings`](../models/mercari/sold-listings.md) | ~0.0012 | sync | Search Mercari US or Japan sold listings by keyword with optional price-range, condition, category, brand, and sort… |
| [`namecheap/auction-detail`](../models/namecheap/auction-detail.md) | ~0.01 | sync | Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted… |
| [`namecheap/auctions`](../models/namecheap/auctions.md) | ~0.01 | sync | List currently running Namecheap Market auctions; optionally filter by TLD. |
| [`namecheap/check-domains`](../models/namecheap/check-domains.md) | ~0.01 | sync | You already know the exact names to check. |
| [`namecheap/market-overview`](../models/namecheap/market-overview.md) | ~0.01 | sync | Get per-collection match counts and a preview for a keyword, or the Market home without a keyword. |
| [`namecheap/marketplace-listings`](../models/namecheap/marketplace-listings.md) | ~0.01 | sync | See which registered names on a keyword are for sale and at what asking price. |
| [`namecheap/search-auctions`](../models/namecheap/search-auctions.md) | ~0.01 | sync | Find current expired-domain auctions or buy-now domains matching keywords (e.g. |
| [`namecheap/search-domains`](../models/namecheap/search-domains.md) | ~0.01 | sync | Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them. |
| [`namecheap/tld-pricing`](../models/namecheap/tld-pricing.md) | ~0.01 | sync | Compare extension prices or look up renewal/transfer cost for a TLD. |
| [`napa/search`](../models/napa/search.md) | 0.01 / call | sync | Search NAPA auto parts by keyword with part number, brand, price, rating and store availability. |
| [`nasdaq/cryptocurrency-quote`](../models/nasdaq/cryptocurrency-quote.md) | 0.01 / call | async | Real-time cryptocurrency price and daily change. Coverage limited to major coins supported by Nasdaq (confirmed: BTC,… |
| [`nasdaq/earnings-calendar`](../models/nasdaq/earnings-calendar.md) | 0.01 / call | async | Earnings calendar for a specified date. Past dates include actual EPS and surprise; future dates include EPS forecasts… |
| [`nasdaq/etf-quote`](../models/nasdaq/etf-quote.md) | 0.01 / call | async | Real-time quote and details for an ETF including price, net change, percentage change, volume, and market status. |
| [`nasdaq/index-detail`](../models/nasdaq/index-detail.md) | 0.01 / call | async | Detailed quote data for a specific market index including price, net change, percentage change, volume, and daily… |
| [`nasdaq/market-indices`](../models/nasdaq/market-indices.md) | 0.01 / call | async | Current values for the NASDAQ Composite index (COMP) including last price, net change, percentage change, volume, and… |
| [`nasdaq/mutual-fund-quote`](../models/nasdaq/mutual-fund-quote.md) | 0.01 / call | async | Quote and details for a mutual fund including NAV and daily change. Mutual funds show isRealTime=false and have no… |
| [`nasdaq/retail-trading-activity`](../models/nasdaq/retail-trading-activity.md) | 0.01 / call | async | Retail Trading Activity Tracker (RTAT) showing the top 5 stocks by percent of retail equity flow, with activity… |
| [`nasdaq/search-symbols`](../models/nasdaq/search-symbols.md) | 0.01 / call | async | Full-text search across stocks, ETFs, funds, and indices by symbol or company name. Returns scored results with… |
| [`nasdaq/stock-dividend-history`](../models/nasdaq/stock-dividend-history.md) | 0.01 / call | async | Dividend history for a stock including ex-dividend date, current yield, annualized dividend, payout ratio, and… |
| [`nasdaq/stock-earnings`](../models/nasdaq/stock-earnings.md) | 0.01 / call | async | Earnings data for a stock: EPS history (previous and upcoming quarters with consensus vs actual) and upcoming earnings… |
| [`nasdaq/stock-financials`](../models/nasdaq/stock-financials.md) | 0.01 / call | async | Financial statements for a stock: Income Statement, Balance Sheet, Cash Flow, and Financial Ratios. Returns 4 periods… |
| [`nasdaq/stock-historical-quotes`](../models/nasdaq/stock-historical-quotes.md) | 0.01 / call | async | Historical OHLCV price data for a symbol. Without explicit date range, defaults to one year ending today. |
| [`nasdaq/stock-institutional-holdings`](../models/nasdaq/stock-institutional-holdings.md) | 0.01 / call | async | Institutional holdings data for a stock: ownership summary, active/new/sold-out position counts, and individual holder… |
| [`nasdaq/stock-news`](../models/nasdaq/stock-news.md) | 0.01 / call | async | Latest news headlines for a stock symbol. Returns articles where the symbol appears as primary or related symbol, with… |
| [`nasdaq/stock-quote`](../models/nasdaq/stock-quote.md) | 0.01 / call | async | Real-time quote for a single equity including last sale price, net change, percentage change, bid/ask, volume, 52-week… |
| [`nasdaq/stock-screener`](../models/nasdaq/stock-screener.md) | 0.01 / call | async | Screen stocks by exchange and market capitalization. Returns paginated results with symbol, name, last sale, change,… |
| [`nasdaq/stock-sec-filings`](../models/nasdaq/stock-sec-filings.md) | 0.01 / call | async | SEC filings for a stock symbol including 10-K, 10-Q, 8-K, and other filing types. Returns filing metadata with links… |
| [`natural-hazards/airport-briefing`](../models/natural-hazards/airport-briefing.md) | example: 0.001249 | sync | Look up current weather observations and terminal forecasts for an airport using its IATA or ICAO code. Returns raw… |
| [`natural-hazards/airport-weather`](../models/natural-hazards/airport-weather.md) | example: 0.010188 | sync | Get current METAR weather observations or TAF forecasts for up to 20 airport locations specified by ICAO code. |
| [`natural-hazards/airports`](../models/natural-hazards/airports.md) | example: 0.016791 | sync | Search worldwide airports, heliports, and landing strips by name, code, country, or facility type. Returns geographic… |
| [`natural-hazards/aviation-hazards`](../models/natural-hazards/aviation-hazards.md) | example: 0.058791 | sync | List active SIGMET and AIRMET advisories or nearby pilot weather reports filtered by hazard type, bulletin scope, or… |
| [`natural-hazards/earthquake-detail`](../models/natural-hazards/earthquake-detail.md) | example: 0.001 | sync | Get seismic metrics, shaking intensity, and event metadata for an individual earthquake using its unique event… |
| [`natural-hazards/earthquake-stats`](../models/natural-hazards/earthquake-stats.md) | example: 0.009 | sync | Get earthquake counts grouped by magnitude range and alert status over recent days or a defined date window. |
| [`natural-hazards/earthquakes`](../models/natural-hazards/earthquakes.md) | example: 0.012 | sync | Search global earthquake records by magnitude, location, alert level, and date range. |
| [`natural-hazards/event-categories`](../models/natural-hazards/event-categories.md) | example: 0.0045 | sync | List the classification categories for natural hazards, providing identifiers and definitions for filtering event feeds. |
| [`natural-hazards/japan-areas`](../models/natural-hazards/japan-areas.md) | example: 0.0045 | sync | List meteorological forecast areas across Japan along with their standard regional area codes. Filter entries by… |
| [`natural-hazards/japan-forecast`](../models/natural-hazards/japan-forecast.md) | example: 0.009 | sync | Retrieve three-day weather, wind, and wave forecasts in Japanese for specific regions across Japan using a six-digit… |
| [`natural-hazards/japan-quake-detail`](../models/natural-hazards/japan-quake-detail.md) | example: 0.002396 | sync | Get seismic intensity levels by prefecture, epicenter details, and tsunami advisories for a specific Japanese… |
| [`natural-hazards/japan-quakes`](../models/natural-hazards/japan-quakes.md) | example: 0.048 | sync | List recent earthquake reports across Japan with intensity measurements, with options to filter by epicenter keyword… |
| [`natural-hazards/japan-volcanoes`](../models/natural-hazards/japan-volcanoes.md) | example: 0.018479 | sync | List active volcanic eruption warnings across Japan with alert levels and affected municipalities using optional… |
| [`natural-hazards/japan-warnings`](../models/natural-hazards/japan-warnings.md) | example: 0.009 | sync | Look up active weather warnings and advisories in force for a specific area of Japan using its six-digit region code. |
| [`natural-hazards/natural-events`](../models/natural-hazards/natural-events.md) | example: 0.048 | sync | List active and concluded natural hazard events including wildfires, storms, volcanoes, and sea ice. Filter by… |
| [`natural-hazards/nearby-airports`](../models/natural-hazards/nearby-airports.md) | example: 0.016791 | sync | List the closest airports to a specified geographic coordinate pair, ordered by distance. |
| [`natural-hazards/significant-earthquakes`](../models/natural-hazards/significant-earthquakes.md) | example: 0.012 | sync | List earthquakes classified as significant by the USGS across a designated timeframe such as the past hour, day, week,… |
| [`natural-hazards/space-weather`](../models/natural-hazards/space-weather.md) | example: 0.020897 | sync | Retrieve recent space weather alert messages or storm scales from yesterday to three days ahead. |
| [`natural-hazards/space-weather-summary`](../models/natural-hazards/space-weather-summary.md) | example: 0.009 | sync | Get current space weather conditions including solar storm scales, solar wind speed, the planetary Kp index, and… |
| [`natural-hazards/tsunami-earthquakes`](../models/natural-hazards/tsunami-earthquakes.md) | example: 0.012 | sync | List earthquakes flagged by the USGS for potential oceanic association based on lookback days and minimum magnitude… |
| [`naukri/company-jobs`](../models/naukri/company-jobs.md) | examples: 0.002084–0.01042 | sync | List active job listings from a specific employer profile on Naukri or Naukrigulf using the company URL. |
| [`naukri/search`](../models/naukri/search.md) | examples: 0.002084–0.008336 | sync | Search job listings on Naukri using keywords. Returns matching job postings with company names, locations, experience… |
| [`naver/ai-mode`](../models/naver/ai-mode.md) | 0.01 / call | sync | Get Naver's AI-generated answer for a query with the answer text, cited sources and follow-up token for continuing the… |
| [`naver/ai-overview`](../models/naver/ai-overview.md) | 0.015 / call | sync | Naver's AI-generated overview answer for a search query, with the cited sources. |
| [`naver/blog-get-blog`](../models/naver/blog-get-blog.md) | ~0.01 | sync | You have a blog_id and need the blog's identity, size or category numbers for list_blog_posts. |
| [`naver/blog-get-post`](../models/naver/blog-get-post.md) | ~0.01 | sync | You have a post URL or its blog_id and log_no (from search_posts or list_blog_posts) and need the exact title and text. |
| [`naver/blog-get-post-comments`](../models/naver/blog-get-post-comments.md) | ~0.01 | sync | You have blog_id and log_no and need reader comments; comment_count on get_post says whether there are any. |
| [`naver/blog-list-blog-posts`](../models/naver/blog-list-blog-posts.md) | ~0.01 | sync | You have a blog_id and want its recent posts or a category's posts. |
| [`naver/blog-search`](../models/naver/blog-search.md) | ~0.032 | sync | Search up to five enriched Naver blog results by keyword with stable cursor pagination: result rank, title, excerpt,… |
| [`naver/blog-search-blogs`](../models/naver/blog-search-blogs.md) | ~0.01 | sync | You know a blogger or blog name but not its blog_id. |
| [`naver/flights`](../models/naver/flights.md) | 0.01 / call | sync | Search domestic and international flight itineraries from Naver Flights using departure codes, arrival codes, dates,… |
| [`naver/knowledge-in`](../models/naver/knowledge-in.md) | 0.01 / call | sync | Search questions, community answers, and related sponsor ads from Naver Knowledge iN by keyword. It returns question… |
| [`naver/maps`](../models/naver/maps.md) | 0.01 / call | sync | Search places on Naver Maps by keyword around a location, with name, category, rating, reviews, address, phone and… |
| [`naver/news-by-section`](../models/naver/news-by-section.md) | example: 0.016188 | sync | List headline and recent news stories from a chosen Naver News section. Takes a topic section identifier and an… |
| [`naver/news-comments`](../models/naver/news-comments.md) | example: 0.001791 | sync | Get reader comments and reaction metrics for a specific Naver News article URL. Returns up to 50 comments sorted by… |
| [`naver/news-rankings`](../models/naver/news-rankings.md) | example: 0.027 | sync | List top-ranked articles across Korean news outlets for the current day, with optional filtering by media organization. |
| [`naver/place-detail`](../models/naver/place-detail.md) | ~0.01 | sync | After place_search, or with an id from a pcmap.place.naver.com / m.place.naver.com / map.naver.com/p/entry/place URL. |
| [`naver/place-photos`](../models/naver/place-photos.md) | ~0.01 | sync | Images of one place. |
| [`naver/place-review-stats`](../models/naver/place-review-stats.md) | ~0.01 | sync | Aggregate review signals for one place without paging the feed. |
| [`naver/place-visitor-reviews`](../models/naver/place-visitor-reviews.md) | ~0.01 | sync | The review feed of one place. |
| [`naver/qa-search`](../models/naver/qa-search.md) | example: 0.006 | sync | Search questions on Naver Knowledge iN by keyword and retrieve question titles, category classifications, and answer… |
| [`naver/search`](../models/naver/search.md) | 0.01 / call | sync | Get Naver web results for a query with organic results, news, blogs, knowledge panels and other Naver sections. |
| [`naver/search-suggest`](../models/naver/search-suggest.md) | example: 0.002396 | sync | Get autocomplete query suggestions from Naver's search box for a specified keyword. |
| [`netease-music/album-detail`](../models/netease-music/album-detail.md) | example: 0.025001 | sync | Retrieve metadata, track listings, artist details, and engagement metrics for a NetEase Cloud Music album using its… |
| [`netease-music/artist-bio`](../models/netease-music/artist-bio.md) | example: 0.025001 | sync | Get the detailed biography, structured profile sections, and related topic articles for an artist on NetEase Cloud… |
| [`netease-music/artist-detail`](../models/netease-music/artist-detail.md) | example: 0.025001 | sync | Get profile information and top popular songs for a NetEase Cloud Music artist using their artist ID or profile URL. |
| [`netease-music/artist-list`](../models/netease-music/artist-list.md) | example: 0.045 | sync | List NetEase Cloud Music artists filtered by geographic region, artist type, and name initial. |
| [`netease-music/artist-mvs`](../models/netease-music/artist-mvs.md) | example: 0.045 | sync | List music videos released by a NetEase Cloud Music artist using their artist ID or profile link. |
| [`netease-music/artist-ranking`](../models/netease-music/artist-ranking.md) | example: 0.045 | sync | List the top 100 artists on NetEase Cloud Music for a selected geographic region. Accepts a target region parameter to… |
| [`netease-music/artist-songs`](../models/netease-music/artist-songs.md) | example: 0.045 | sync | List songs by a NetEase Cloud Music artist ordered by popularity or release time using an artist ID or profile URL. |
| [`netease-music/comment-replies`](../models/netease-music/comment-replies.md) | example: 0.014395 | sync | List replies under a specific comment on a NetEase Cloud Music song using the song ID and comment ID. |
| [`netease-music/comments`](../models/netease-music/comments.md) | examples: 0.001–0.02 | sync | List comments, likes, and user details for any NetEase Cloud Music track using its song ID or URL. |
| [`netease-music/creator-playlists`](../models/netease-music/creator-playlists.md) | example: 0.045 | sync | List public playlists created and saved by a NetEase Cloud Music user using their user ID or profile link. The results… |
| [`netease-music/digital-album-sales`](../models/netease-music/digital-album-sales.md) | example: 0.045 | sync | Get daily rankings of best-selling digital albums and singles on NetEase Cloud Music with sales volumes and… |
| [`netease-music/episode-ranking`](../models/netease-music/episode-ranking.md) | example: 0.045 | sync | List the top 100 podcast episodes on NetEase Cloud Music without requiring any query parameters. Returns chart… |
| [`netease-music/featured-playlists`](../models/netease-music/featured-playlists.md) | example: 0.045 | sync | List editor-curated playlists from NetEase Cloud Music for all music or filtered by category. |
| [`netease-music/mv-detail`](../models/netease-music/mv-detail.md) | example: 0.025001 | sync | Retrieve metadata, performance metrics, and artist information for a specific NetEase Cloud Music video using its… |
| [`netease-music/mv-list`](../models/netease-music/mv-list.md) | example: 0.045 | sync | List music videos from NetEase Cloud Music with filters for artist region and video category, sorted by popularity or… |
| [`netease-music/mv-ranking`](../models/netease-music/mv-ranking.md) | example: 0.045 | sync | List ranked music videos from NetEase Cloud Music for all regions or a specific territory. Accepts an area filter and… |
| [`netease-music/new-albums`](../models/netease-music/new-albums.md) | example: 0.045 | sync | List newly released albums on NetEase Cloud Music filtered by regional market. Returns album titles, artists, record… |
| [`netease-music/new-songs`](../models/netease-music/new-songs.md) | example: 0.019022 | sync | List the 100 newest featured tracks on NetEase Cloud Music filtered by geographic area. Each entry includes track… |
| [`netease-music/playlist`](../models/netease-music/playlist.md) | examples: 0.001–0.005 | sync | Retrieve tracks, rankings, and metadata from a NetEase Cloud Music playlist using its numeric ID or URL. |
| [`netease-music/playlist-tags`](../models/netease-music/playlist-tags.md) | example: 0.0045 | sync | List standard playlist category tags from NetEase Cloud Music, including popularity status and sorting ranks, with an… |
| [`netease-music/podcast-categories`](../models/netease-music/podcast-categories.md) | example: 0.0045 | sync | List podcast categories available on NetEase Cloud Music along with category identifiers, display names, and icon… |
| [`netease-music/podcast-detail`](../models/netease-music/podcast-detail.md) | example: 0.025001 | sync | Get metadata, host information, subscriber metrics, and category details for a specific NetEase Cloud Music podcast… |
| [`netease-music/podcast-episodes`](../models/netease-music/podcast-episodes.md) | example: 0.045 | sync | List episodes for a specific NetEase Cloud Music podcast with duration, play counts, and engagement metrics using a… |
| [`netease-music/podcast-ranking`](../models/netease-music/podcast-ranking.md) | example: 0.045 | sync | List the rising or most popular podcast charts from NetEase Cloud Music with heat scores and ranking history. |
| [`netease-music/popular-podcasts`](../models/netease-music/popular-podcasts.md) | example: 0.045 | sync | List popular podcasts on NetEase Cloud Music, including host details, category tags, episode counts, and play… |
| [`netease-music/search`](../models/netease-music/search.md) | example: 0.045 | sync | Search NetEase Cloud Music for songs, playlists, artists, and albums using text queries. Returns matching track and… |
| [`netease-music/similar-playlists`](../models/netease-music/similar-playlists.md) | example: 0.045 | sync | List public playlists recommended by NetEase Cloud Music for a target song ID or URL. Returns playlist metadata such… |
| [`netease-music/similar-songs`](../models/netease-music/similar-songs.md) | example: 0.045 | sync | List recommended similar tracks for a given NetEase Cloud Music song ID or song URL. Returns track metadata including… |
| [`netease-music/song-detail`](../models/netease-music/song-detail.md) | example: 0.025001 | sync | Get track metadata, album information, popularity metrics, and timestamped lyrics for a NetEase Cloud Music song ID or… |
| [`netease-music/song-facts`](../models/netease-music/song-facts.md) | example: 0.025001 | sync | Retrieve encyclopedia metadata, genre classifications, mood tags, and favorite counts for a track using its NetEase… |
| [`netease-music/top-artists`](../models/netease-music/top-artists.md) | example: 0.045 | sync | List the top 100 popular artists on NetEase Cloud Music along with their ranking, song counts, and album counts.… |
| [`netease-music/top-playlists`](../models/netease-music/top-playlists.md) | example: 0.045 | sync | List top-ranked and trending playlists on NetEase Cloud Music across all categories or filtered by a specific music… |
| [`netease-music/toplist`](../models/netease-music/toplist.md) | examples: 0.001–0.005 | sync | Retrieve current music chart rankings, track metadata, and playlist performance metrics from NetEase Cloud Music using… |
| [`netease-music/toplist-catalog`](../models/netease-music/toplist-catalog.md) | example: 0.045 | sync | List official charts from NetEase Cloud Music, including play counts, subscriber counts, and preview tracks, filtered… |
| [`netease-music/trending-searches`](../models/netease-music/trending-searches.md) | example: 0.0045 | sync | List current trending search queries on NetEase Cloud Music with their ranks and popularity heat scores. Accepts an… |
| [`newegg/open-box`](../models/newegg/open-box.md) | ~0.01 | sync | Open-box availability on Newegg US for a model number or product keywords: the retailer's Open Box facet, only… |
| [`newegg/product`](../models/newegg/product.md) | ~0.01 | sync | Live price and stock for one Newegg US item number (N82E16814932771, 14-932-771, open-box variant 14-932-771R, or… |
| [`newegg/reviews`](../models/newegg/reviews.md) | ~0.01 | sync | Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display… |
| [`newegg/search`](../models/newegg/search.md) | ~0.01 | sync | Search Newegg US by model number, SKU-like keyword or product name. |

Page 17 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-16.md) · [Next page](api-18.md)
