# SandBase data APIs · `shop-app/merchant-products` to `sunbiz/fictitious-names-by-owner`

Page 22 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-21.md) · [Next page](api-23.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`shop-app/merchant-products`](../models/shop-app/merchant-products.md) | 0.03 / call | sync | Retrieves one page of a merchant's in-stock product listing, sorted by the site's most-sales order, in a single… |
| [`shop-app/product-details`](../models/shop-app/product-details.md) | 0.03 / call | sync | Retrieves full details for a single product including current price, original price (if discounted), images, rating,… |
| [`shop-app/search-autocomplete`](../models/shop-app/search-autocomplete.md) | 0.03 / call | sync | Fetches search autocomplete suggestions for a query prefix. Returns both query suggestions (text completions) and… |
| [`shop-app/search-merchants-by-category`](../models/shop-app/search-merchants-by-category.md) | 0.03 / call | sync | Searches for merchants within a shop.app category page. |
| [`shop-app/search-products`](../models/shop-app/search-products.md) | 0.03 / call | sync | Searches shop.app products globally by a free-text keyword and returns one page of matching products from the site's… |
| [`shopee/categories`](../models/shopee/categories.md) | example: 0.001 | sync | List the full category hierarchy for a specific regional Shopee store. |
| [`shopee/flash-sales`](../models/shopee/flash-sales.md) | example: 0.025397 | sync | List flash sale products displayed on the home page of a regional Shopee store. Takes an optional country code and an… |
| [`shopee/home-feed`](../models/shopee/home-feed.md) | example: 0.045 | sync | List products featured in the Daily Discover home page feed across supported Shopee country stores. Returns platform… |
| [`shopee/official-shops`](../models/shopee/official-shops.md) | example: 0.045 | sync | List official brand shops for a specific Shopee regional market using country codes. Returns 100 shops per page with… |
| [`shopee/search-suggest`](../models/shopee/search-suggest.md) | example: 0.001 | sync | Get autocomplete search query recommendations and their platform rankings for a keyword on Shopee regional marketplaces. |
| [`shopee/search/facets`](../models/shopee/search/facets.md) | 0.028571 / call | sync | Get the category facets Shopee shows for a search keyword, to see which categories a query maps to on each site. |
| [`shopee/trending-searches`](../models/shopee/trending-searches.md) | example: 0.001 | sync | List current trending search terms across regional Shopee marketplaces by country code. |
| [`shopify/catalog-lookup-catalog`](../models/shopify/catalog-lookup-catalog.md) | ~0.01 | sync | Look up 1–50 products using product_ids returned by search, or product URLs. |
| [`shopify/catalog-search-catalog`](../models/shopify/catalog-search-catalog.md) | ~0.01 | sync | Search products across Shopify merchants by query, such as trail running shoes under $150. |
| [`shopify/collections`](../models/shopify/collections.md) | example: 0.097188 | sync | List product collections from any public Shopify store using its domain. |
| [`shopify/product`](../models/shopify/product.md) | ~0.00085 | sync | Look up one product on any public Shopify store by its handle or product page URL and get title, vendor, type, tags,… |
| [`shopify/products`](../models/shopify/products.md) | ~0.00085 | sync | List the products of any public Shopify store by its domain, a page at a time, with title, vendor, type, tags, price… |
| [`shopify/search`](../models/shopify/search.md) | ~0.00085 | sync | Search one public Shopify store's products by keyword with the store's own search and get its top matches with title,… |
| [`shopify/store`](../models/shopify/store.md) | ~0.00085 | sync | Look up any public Shopify store by its domain and get its name, description, currency, country and city, the… |
| [`shopify/storefront-lookup-catalog`](../models/shopify/storefront-lookup-catalog.md) | ~0.01 | sync | Look up 1–10 product_ids within store_domain. |
| [`shopify/storefront-search-catalog`](../models/shopify/storefront-search-catalog.md) | ~0.01 | sync | Search products in a Shopify store by store_domain and query, or leave query empty to browse. |
| [`similarweb/marketing-channel-share`](../models/similarweb/marketing-channel-share.md) | ~0.5 | sync | Get the share of a website's visits from each marketing channel (direct, search, social, referrals, mail, display) for… |
| [`similarweb/outgoing-referrals`](../models/similarweb/outgoing-referrals.md) | ~0.3 | sync | Get the websites a site's visitors go to next, with visits, share and change for each destination. |
| [`similarweb/ppc-spend`](../models/similarweb/ppc-spend.md) | ~0.075 | sync | Get a website's estimated monthly paid-search (PPC) ad spend in USD. |
| [`similarweb/referrals`](../models/similarweb/referrals.md) | ~0.3 | sync | Get the websites a site's referral traffic comes from, with visits, share and change for each referrer. |
| [`similarweb/search`](../models/similarweb/search.md) | example: 0.002084 | sync | Look up estimated traffic metrics, engagement rates, and category rankings for a target domain. |
| [`similarweb/traffic-engagement`](../models/similarweb/traffic-engagement.md) | ~0.075 | sync | Get a website's traffic and engagement metrics month by month: visits, page views, visit duration, bounce rate and more. |
| [`similarweb/website-top-geographies`](../models/similarweb/website-top-geographies.md) | ~0.225 | sync | Get the countries a website's traffic comes from, with share and visits for each country. |
| [`sketchfab/get-model`](../models/sketchfab/get-model.md) | ~0.01 | sync | Details and the credit line for a model found with search_models or pasted from sketchfab.com. |
| [`sketchfab/get-user`](../models/sketchfab/get-user.md) | ~0.01 | sync | Who made a model, or how active a creator or institution (e.g. |
| [`sketchfab/search-models`](../models/sketchfab/search-models.md) | ~0.01 | sync | Find a usable 3D asset, e.g. |
| [`skills-sh/get-skill`](../models/skills-sh/get-skill.md) | ~0.002 | sync | Inspecting a specific agent skill's instructions, description, and CLI install command. |
| [`skills-sh/list-leaderboard`](../models/skills-sh/list-leaderboard.md) | ~0.002 | sync | Discovering the most-installed agent skills on skills.sh. |
| [`skills-sh/search-skills`](../models/skills-sh/search-skills.md) | ~0.002 | sync | Finding reusable AI agent skills by framework, tool, or capability. |
| [`skyscanner/autocomplete`](../models/skyscanner/autocomplete.md) | 0.01 / call | sync | Search for Skyscanner location suggestions including airports, cities, countries, and landmarks based on a text query. |
| [`skyscanner/car-rental`](../models/skyscanner/car-rental.md) | 0.01 / call | sync | Search car rental options across suppliers on Skyscanner using location identifiers and travel dates. Returns vehicle… |
| [`skyscanner/flights`](../models/skyscanner/flights.md) | 0.01 / call | sync | Search flight itineraries, schedules, and ticket rates across travel agencies and airlines. Requires departure and… |
| [`skyscanner/hotels`](../models/skyscanner/hotels.md) | 0.01 / call | sync | Search hotel listings, property details, and partner room rates for specific travel dates using Skyscanner location… |
| [`slickdeals/deal`](../models/slickdeals/deal.md) | ~0.00213 | sync | Fetch one Slickdeals deal by URL and get title, price, list price, store, coupon code, score, views, comments, and… |
| [`slickdeals/search`](../models/slickdeals/search.md) | ~0.00213 | sync | Search Slickdeals deals by keyword with optional sort, price, discount, and page filters and get title, price, list… |
| [`smartrecruiters/find-companies`](../models/smartrecruiters/find-companies.md) | ~0.01 | sync | When you know an employer's name but not its SmartRecruiters identifier. |
| [`smartrecruiters/get-job`](../models/smartrecruiters/get-job.md) | ~0.01 | sync | For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>,… |
| [`smartrecruiters/list-company-jobs`](../models/smartrecruiters/list-company-jobs.md) | ~0.01 | sync | To enumerate a company's openings, e.g. |
| [`smartrecruiters/search-jobs`](../models/smartrecruiters/search-jobs.md) | ~0.01 | sync | Start here for a keyword or cross-company search, or for a company's newest openings. |
| [`snapchat/highlights`](../models/snapchat/highlights.md) | example: 0.002459 | sync | Get permanent Story highlights from a Snapchat profile using a username or profile URL. |
| [`snapchat/profile`](../models/snapchat/profile.md) | ~0.0011 | sync | Fetch a Snapchat user's public profile by username: display name, bio, subscriber count, and recent public content. |
| [`snapchat/spotlight`](../models/snapchat/spotlight.md) | ~0.0012 | sync | Get metadata, engagement statistics, and media links for a public Snapchat Spotlight post using its URL or video… |
| [`snapchat/stories`](../models/snapchat/stories.md) | example: 0.002084 | sync | Retrieve currently active public stories for a given Snapchat creator using their username or profile URL. |
| [`snapchat/user-posts`](../models/snapchat/user-posts.md) | example: 0.002084 | sync | List public Spotlight videos and clip metrics from a specified Snapchat creator profile. Provide a handle or profile… |
| [`snapchat/video`](../models/snapchat/video.md) | example: 0.002084 | sync | Look up metadata, media links, and engagement metrics for a public Snapchat Spotlight video using its URL. |
| [`soundcloud/artist`](../models/soundcloud/artist.md) | example: 0.002084 | sync | Look up public metadata and account statistics for a SoundCloud artist using their profile URL. |
| [`soundcloud/artist-albums`](../models/soundcloud/artist-albums.md) | example: 0.00575 | sync | List public albums released by a specific SoundCloud artist using their profile URL, numeric user ID, or track link. |
| [`soundcloud/artist-feed`](../models/soundcloud/artist-feed.md) | example: 0.00575 | sync | List chronological profile activity, including uploads and reposts, for a specified SoundCloud artist. Accepts an… |
| [`soundcloud/artist-likes`](../models/soundcloud/artist-likes.md) | example: 0.00575 | sync | List tracks and playlists liked by a specific SoundCloud user, ordered with the most recent likes first. |
| [`soundcloud/artist-links`](../models/soundcloud/artist-links.md) | example: 0.001249 | sync | List the external website URLs and social media links displayed on a SoundCloud artist profile using their profile URL… |
| [`soundcloud/artist-playlists`](../models/soundcloud/artist-playlists.md) | example: 0.00575 | sync | List public playlists curated by a specific SoundCloud artist using their profile link or numeric ID. |
| [`soundcloud/artist-spotlight`](../models/soundcloud/artist-spotlight.md) | example: 0.00575 | sync | List pinned tracks and playlists from a SoundCloud artist profile using their profile URL or artist ID. |
| [`soundcloud/artist-top-tracks`](../models/soundcloud/artist-top-tracks.md) | example: 0.00575 | sync | Get up to 20 of an artist's most played tracks on SoundCloud using an artist profile URL, track URL, or user ID. |
| [`soundcloud/artist-tracks`](../models/soundcloud/artist-tracks.md) | example: 0.00575 | sync | List the most recent public tracks uploaded by a SoundCloud artist using their profile URL or artist ID. |
| [`soundcloud/chart-selections`](../models/soundcloud/chart-selections.md) | example: 0.00575 | sync | List curated playlist groups featured on the SoundCloud Charts page, including category titles, playlist links, and… |
| [`soundcloud/comments`](../models/soundcloud/comments.md) | example: 0.00575 | sync | List public comments for a specific SoundCloud track ordered from newest to oldest. Requires a numeric track ID and… |
| [`soundcloud/followers`](../models/soundcloud/followers.md) | example: 0.00575 | sync | List accounts following a specified SoundCloud artist using their profile URL, numeric ID, or track link. Returns… |
| [`soundcloud/following`](../models/soundcloud/following.md) | example: 0.00575 | sync | List the accounts that a specific SoundCloud user follows using a profile link, track link, or numeric user ID. |
| [`soundcloud/likers`](../models/soundcloud/likers.md) | example: 0.00575 | sync | List user accounts that liked a specific SoundCloud track in reverse chronological order. Requires a numeric track ID. |
| [`soundcloud/playlist`](../models/soundcloud/playlist.md) | example: 0.002084 | sync | Get metadata, track counts, and engagement statistics for a SoundCloud playlist using its URL. |
| [`soundcloud/playlist-likers`](../models/soundcloud/playlist-likers.md) | example: 0.00575 | sync | List accounts that liked a specific SoundCloud playlist or album, ordered from most recent to oldest. Requires a… |
| [`soundcloud/playlist-reposters`](../models/soundcloud/playlist-reposters.md) | example: 0.00575 | sync | List SoundCloud accounts that reposted a specific playlist or album, ordered from most recent to oldest. Takes a… |
| [`soundcloud/related-tracks`](../models/soundcloud/related-tracks.md) | example: 0.00575 | sync | List recommended and related tracks for a given SoundCloud track ID. Returns track metadata, artist details, and… |
| [`soundcloud/reposters`](../models/soundcloud/reposters.md) | example: 0.00575 | sync | List SoundCloud profiles that reposted a specific track, ordered from most recent to oldest. Requires a numeric track… |
| [`soundcloud/search`](../models/soundcloud/search.md) | examples: 0.002084–0.01042 | sync | Search tracks on SoundCloud by keyword to retrieve audio metadata, engagement metrics, and artist information. |
| [`soundcloud/search-albums`](../models/soundcloud/search-albums.md) | example: 0.00575 | sync | Search for SoundCloud albums matching a specified keyword query. Returns album metadata, track totals, artist details,… |
| [`soundcloud/search-playlists`](../models/soundcloud/search-playlists.md) | examples: 0.002084–0.006252 | sync | Search playlists and audio sets on SoundCloud using keyword queries. Returns playlist metadata including track counts,… |
| [`soundcloud/search-users`](../models/soundcloud/search-users.md) | examples: 0.002084–0.006252 | sync | Search for SoundCloud user profiles, artists, and creators using a text query. Returns account details including… |
| [`soundcloud/tag`](../models/soundcloud/tag.md) | example: 0.00575 | sync | List the newest public tracks on SoundCloud associated with a specific tag. Filter by tag name to retrieve track… |
| [`soundcloud/track`](../models/soundcloud/track.md) | 0.00015 / call | async | Get a SoundCloud track by artist and track slug with title, duration, plays, likes, reposts, comments, genre, artwork… |
| [`soundcloud/track-playlists`](../models/soundcloud/track-playlists.md) | example: 0.00575 | sync | List public SoundCloud playlists that include a specific track ID. Returns playlist metadata, track counts, and… |
| [`soundcloud/user-comments`](../models/soundcloud/user-comments.md) | example: 0.00575 | sync | List public comments posted by a specific SoundCloud account across any track. Provide an artist profile URL, numeric… |
| [`soundcloud/user-reposts`](../models/soundcloud/user-reposts.md) | example: 0.00575 | sync | List tracks and playlists reposted by a specific SoundCloud user using their profile URL or user ID. |
| [`spotify/album`](../models/spotify/album.md) | ~0.0012 | sync | Fetch a Spotify album's tracklist, play counts, label, and release details by album URL or ID. |
| [`spotify/artist`](../models/spotify/artist.md) | ~0.0012 | sync | Fetch a Spotify artist's discography (albums, singles, top tracks) and metadata by artist URL or ID. |
| [`spotify/episode`](../models/spotify/episode.md) | example: 0.002084 | sync | Get metadata and media details for a specific Spotify podcast episode using its URL, URI, or episode ID. |
| [`spotify/lyrics`](../models/spotify/lyrics.md) | example: 0.001791 | sync | Get plain text lyrics and synchronized line timestamps for a track using its Spotify URL, URI, or ID. |
| [`spotify/play-count`](../models/spotify/play-count.md) | ~0.0022 | sync | Fetch stream counts and stats for a Spotify track, album, or artist URL. |
| [`spotify/playlist`](../models/spotify/playlist.md) | example: 0.002084 | sync | Retrieve metadata and track listings for a Spotify playlist using its URL, URI, or identifier. |
| [`spotify/podcast`](../models/spotify/podcast.md) | ~0.0012 | sync | Fetch a Spotify podcast show's name, publisher, description, rating, and topics by show URL or ID. |
| [`spotify/podcast-episodes`](../models/spotify/podcast-episodes.md) | ~0.0012 | sync | List a Spotify podcast show's episodes with titles, durations, descriptions, and release dates by show URL or ID. |
| [`spotify/profile`](../models/spotify/profile.md) | example: 0.002084 | sync | Look up metadata and track listings for Spotify entities using an open.spotify.com URL, Spotify URI, or raw entity ID. |
| [`spotify/search`](../models/spotify/search.md) | ~0.0012 | sync | Search Spotify for matching tracks, albums, artists, podcasts, and playlists by keyword. |
| [`spotify/track`](../models/spotify/track.md) | ~0.0012 | sync | Fetch a Spotify track's play count, popularity, duration, and album details by track URL or ID. |
| [`spotify/user`](../models/spotify/user.md) | example: 0.002084 | sync | Get public profile information, verification status, and public playlists for a Spotify user account using their… |
| [`sprouts/product`](../models/sprouts/product.md) | 0.00015 / call | async | Get a Sprouts Farmers Market product by URL with name, price, size, description and store availability. |
| [`sprouts/search`](../models/sprouts/search.md) | 0.00015 / call | async | Search Sprouts Farmers Market grocery products by keyword with name, price, size and product URL, optionally for a… |
| [`sspai/feed`](../models/sspai/feed.md) | example: 0.012 | sync | List recommended articles from the SSPAI front page with metadata including title, author, summary, and engagement… |
| [`sspai/post-detail`](../models/sspai/post-detail.md) | example: 0.025001 | sync | Retrieve full article text and metadata from SSPAI using an article link or post ID. |
| [`sspai/search`](../models/sspai/search.md) | example: 0.045 | sync | Search SSPAI articles with titles matching a given keyword. Returns up to 20 article summaries per page along with… |
| [`sspai/tag-posts`](../models/sspai/tag-posts.md) | example: 0.045 | sync | List SSPAI articles filed under a specific tag in reverse chronological order. Accepts a tag name and returns article… |
| [`stackoverflow/answers`](../models/stackoverflow/answers.md) | example: 0.019188 | sync | List answers for a specific Stack Overflow or Stack Exchange question by providing its link or numeric ID. Each entry… |
| [`stackoverflow/post-detail`](../models/stackoverflow/post-detail.md) | example: 0.001 | sync | Get full question details from Stack Overflow or Stack Exchange sites using a question URL or ID. Returns the… |
| [`stackoverflow/profile`](../models/stackoverflow/profile.md) | example: 0.009 | sync | Get public profile details for a Stack Overflow or Stack Exchange user using their account ID or profile link. |
| [`stackoverflow/search`](../models/stackoverflow/search.md) | example: 0.006 | sync | Search questions across Stack Overflow or other Stack Exchange communities using keywords and optional tag filters.… |
| [`stackoverflow/trending`](../models/stackoverflow/trending.md) | example: 0.006 | sync | List hot, top-voted, or recently active questions from Stack Overflow and other Stack Exchange sites, with optional… |
| [`startpage/search`](../models/startpage/search.md) | 0.01 / call | sync | Search Startpage and retrieve organic web results, snippets, source URLs, and pagination details for a text query. |
| [`statcan/changed-tables`](../models/statcan/changed-tables.md) | ~0.01 | sync | To see what was published on a given day, or to check whether a table was refreshed before re-reading it. |
| [`statcan/daily-release`](../models/statcan/daily-release.md) | ~0.01 | sync | To read or cite a StatCan release (CPI, Labour Force Survey, GDP) as published, and to find the tables behind it. |
| [`statcan/daily-releases`](../models/statcan/daily-releases.md) | ~0.01 | sync | To see what Statistics Canada released most recently. |
| [`statcan/search-tables`](../models/statcan/search-tables.md) | ~0.01 | sync | Start here to find the table for a topic (CPI, population estimates, labour force, farm cash receipts) or to resolve a… |
| [`statcan/table-data`](../models/statcan/table-data.md) | ~0.01 | sync | To get numbers from a table: CPI for Edmonton, Alberta population, labour force by province, farm cash receipts. |
| [`statcan/table-metadata`](../models/statcan/table-metadata.md) | ~0.01 | sync | After search_tables, to see a table's dimensions and member names before calling table_data; or to resolve a table… |
| [`statcan/vector-data`](../models/statcan/vector-data.md) | ~0.01 | sync | When a vector id is already known (from table_data, a StatCan page or a citation), e.g. |
| [`steam/app`](../models/steam/app.md) | 0.00015 / call | async | Get a Steam game or app by app ID with title, price, discount, release date, developer, publisher, genres, review… |
| [`steam/app-reviews`](../models/steam/app-reviews.md) | 0.03 / call | sync | Get user reviews for a Steam product with filtering and cursor-based pagination. Returns reviews with author info… |
| [`steam/browse-games`](../models/steam/browse-games.md) | ~0.01 | sync | Free games feed (filter free) or a deal feed (filter discounted, optionally min_discount_percent). |
| [`steam/current-players`](../models/steam/current-players.md) | ~0.01 | sync | How many people are playing a game right now. |
| [`steam/featured`](../models/steam/featured.md) | 0.03 / call | sync | Get featured, special, trending, and top-selling products from the Steam store. Returns products grouped by category… |
| [`steam/game-news`](../models/steam/game-news.md) | ~0.01 | sync | Latest announcements or patch notes for a game. |
| [`steam/game-prices`](../models/steam/game-prices.md) | ~0.01 | sync | Compare prices or discounts for a batch of known appids in one storefront country. |
| [`steam/most-played`](../models/steam/most-played.md) | ~0.01 | sync | What is being played right now. |
| [`steam/search`](../models/steam/search.md) | 0.00015 / call | async | Search the Steam store by keyword and get games and apps with app ID, title, price, discount, release date and review… |
| [`steam/top-sellers`](../models/steam/top-sellers.md) | ~0.01 | sync | Best-selling games this week in a country, with prices. |
| [`stepstone/company`](../models/stepstone/company.md) | example: 0.001 | sync | Fetch company profile details from StepStone using a company page URL, slug, or company identifier. |
| [`stepstone/company-jobs`](../models/stepstone/company-jobs.md) | example: 0.0075 | sync | List active job postings for a specific company on StepStone using a company URL, slug, or ID. Returns up to 25 job… |
| [`stepstone/job-detail`](../models/stepstone/job-detail.md) | example: 0.001 | sync | Look up full job posting details from StepStone Germany or Austria using a job ID or URL. |
| [`stepstone/search`](../models/stepstone/search.md) | examples: 0.002084–0.02084 | sync | Search job listings on StepStone by job title or skill keyword and optional location. Returns matching postings with… |
| [`stockanalysis/market-movers-premarket`](../models/stockanalysis/market-movers-premarket.md) | 0.01 / call | async | Top gainers, losers, and most active stocks in the pre-market session. Each category contains query metadata and a… |
| [`stockanalysis/search-stocks`](../models/stockanalysis/search-stocks.md) | 0.01 / call | async | Full-text search for stocks and ETFs by company name or ticker symbol. Returns matches across multiple global… |
| [`stockanalysis/stock-financials-income`](../models/stockanalysis/stock-financials-income.md) | 0.01 / call | async | Detailed income statement for a stock. Returns annual financial data including revenue, gross profit, operating… |
| [`stockanalysis/stock-list`](../models/stockanalysis/stock-list.md) | 0.01 / call | async | Stocks from a curated stock list by URL slug. Returns the list title, description, stock count, and an array of stock… |
| [`stockanalysis/stock-overview`](../models/stockanalysis/stock-overview.md) | 0.01 / call | async | Real-time quote overview for a stock symbol. Returns current price, change, volume, exchange, market status, 52-week… |
| [`stockanalysis/stock-statistics`](../models/stockanalysis/stock-statistics.md) | 0.01 / call | async | Comprehensive statistics for a stock organized into categorized sections. Each section contains a text summary and a… |
| [`stockx/browse-options`](../models/stockx/browse-options.md) | ~0.01 | sync | Look up valid sort ids and brand aliases before calling search_products or browse_products. |
| [`stockx/browse-products`](../models/stockx/browse-products.md) | ~0.01 | sync | Walk a catalogue slice by category, brand, size, price range or gender instead of free text. |
| [`stockx/get-price-levels`](../models/stockx/get-price-levels.md) | ~0.01 | sync | Market depth for a product or one size variant. |
| [`stockx/get-product`](../models/stockx/get-product.md) | ~0.01 | sync | Price and market check for one known product. |
| [`stockx/get-sales`](../models/stockx/get-sales.md) | ~0.01 | sync | Recent sale prices for a product or one size. |
| [`stockx/search-products`](../models/stockx/search-products.md) | ~0.01 | sync | Find products and their url_key by keyword. |
| [`stubhub/search`](../models/stubhub/search.md) | ~0.01 | sync | Search public StubHub events by keywords such as an artist, team, venue or city. |
| [`substack/comments`](../models/substack/comments.md) | examples: 0.002084–0.01042 | sync | List comments, replies, like counts, and commenter profiles from a specific Substack post URL. |
| [`substack/notes`](../models/substack/notes.md) | examples: 0.002084–0.016672 | sync | List short-form notes and restacks for a specific Substack creator using their username or profile URL. |
| [`substack/post-search`](../models/substack/post-search.md) | example: 0.002876 | sync | Search public Substack posts across all publications by keyword. Returns matching articles with engagement metrics,… |
| [`substack/posts`](../models/substack/posts.md) | ~0.0444 | sync | Pull posts from any Substack publication by its URL, or pass a single post URL (…/p/slug) to fetch just that one… |
| [`substack/profile`](../models/substack/profile.md) | example: 0.002084 | sync | Look up account metadata, follower counts, and associated newsletters for any Substack author using their handle or… |
| [`substack/publication`](../models/substack/publication.md) | example: 0.002084 | sync | Look up profile metadata and author information for a Substack newsletter using its URL. |
| [`substack/search`](../models/substack/search.md) | examples: 0.002084–0.006252 | sync | Search Substack newsletters and creator profiles using a keyword query. |
| [`successfactors/get-job`](../models/successfactors/get-job.md) | ~0.01 | sync | With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs… |
| [`successfactors/search-jobs`](../models/successfactors/search-jobs.md) | ~0.01 | sync | Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets,… |
| [`sunbiz/entity`](../models/sunbiz/entity.md) | ~0.01 | sync | Look up a Florida corporate registration by document number. |
| [`sunbiz/fictitious-name`](../models/sunbiz/fictitious-name.md) | ~0.01 | sync | Resolve a DBA registration number from fictitious_names or fictitious_names_by_owner to its owning entity or individual. |
| [`sunbiz/fictitious-name-events`](../models/sunbiz/fictitious-name-events.md) | ~0.01 | sync | Inspect the amendments filed against a DBA registration; the detail function's events_filed says whether any exist. |
| [`sunbiz/fictitious-names`](../models/sunbiz/fictitious-names.md) | ~0.01 | sync | Find a Florida trade name / DBA and the registration number behind it; then call fictitious_name for the owner entity. |
| [`sunbiz/fictitious-names-by-owner`](../models/sunbiz/fictitious-names-by-owner.md) | ~0.01 | sync | Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under. |

Page 22 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-21.md) · [Next page](api-23.md)
