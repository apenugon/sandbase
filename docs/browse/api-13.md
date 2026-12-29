# SandBase data APIs · `google/scholar` to `imdb/title-release-expectation-query`

Page 13 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-12.md) · [Next page](api-14.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`google/scholar`](../models/google/scholar.md) | ~0.00085 | sync | Search Google Scholar for academic papers with title, authors, citation count, and PDF link. |
| [`google/scholar-author`](../models/google/scholar-author.md) | 0.01 / call | sync | Get a Google Scholar author profile by author ID with affiliation, interests, citation counts, h-index, co-authors and… |
| [`google/scholar-case-law`](../models/google/scholar-case-law.md) | 0.01 / call | sync | Retrieve legal case details from Google Scholar using a case identifier. The response contains court data, citations,… |
| [`google/search`](../models/google/search.md) | 0.01 / call | sync | Get Google web results for a query with organic results, knowledge graph, local pack, top stories, related questions… |
| [`google/short-videos`](../models/google/short-videos.md) | 0.01 / call | sync | Get Google's Short Videos results for a query: short-form clips from YouTube Shorts, TikTok, Instagram and others with… |
| [`google/sports`](../models/google/sports.md) | 0.01 / call | sync | Retrieve sports data including schedules, standings, player rosters, and tournament brackets using Google Knowledge… |
| [`google/translate`](../models/google/translate.md) | 0.01 / call | sync | Translate text with Google Translate between a source and target language code and get the translation with detected… |
| [`google/travel-explore`](../models/google/travel-explore.md) | 0.01 / call | sync | Explore destinations from a departure airport on Google Travel, with cheapest flight and hotel prices, dates and… |
| [`google/trends`](../models/google/trends.md) | 0.01 / call | sync | Get Google Trends data for up to five keywords: interest over time, interest by region, related topics and related… |
| [`google/trends-autocomplete`](../models/google/trends-autocomplete.md) | 0.01 / call | sync | Get Google Trends topic and query suggestions for a keyword, with the topic ID to use in Google Trends lookups. |
| [`google/trends-trending-now`](../models/google/trends-trending-now.md) | 0.01 / call | sync | List searches trending right now on Google in a country, with search volume, growth, start time and related queries,… |
| [`google/videos`](../models/google/videos.md) | ~0.00085 | sync | Search Google for video results (YouTube and others) with title, link, thumbnail, and source. |
| [`gov-contracts/au-contracts`](../models/gov-contracts/au-contracts.md) | example: 0.024 | sync | List recently released Australian federal government contracts within a chosen date range of up to 31 days. |
| [`gov-contracts/cl-tender-detail`](../models/gov-contracts/cl-tender-detail.md) | example: 0.002396 | sync | Retrieve comprehensive metadata for a single Chilean public procurement tender using its tender identifier, OCID, or… |
| [`gov-contracts/cl-tenders`](../models/gov-contracts/cl-tenders.md) | example: 0.0045 | sync | List public tender identifiers and official reference URLs for Chilean government procurement by month and year. |
| [`gov-contracts/eu-awards`](../models/gov-contracts/eu-awards.md) | example: 0.019188 | sync | Search EU and EEA public contract award notices by country, CPV classification, date range, or keyword. Returns… |
| [`gov-contracts/eu-tender-detail`](../models/gov-contracts/eu-tender-detail.md) | example: 0.002876 | sync | Look up details for an EU public procurement notice using its TED notice number or URL. Returns buyer details, tender… |
| [`gov-contracts/pl-tender-detail`](../models/gov-contracts/pl-tender-detail.md) | example: 0.002396 | sync | Look up full details for a Polish public procurement notice using its BZP number. |
| [`gov-contracts/pl-tenders`](../models/gov-contracts/pl-tenders.md) | example: 0.024 | sync | Search public procurement notices from the Polish BZP bulletin by keyword, CPV code, buyer name, or publication date… |
| [`gov-contracts/ua-recent-tenders`](../models/gov-contracts/ua-recent-tenders.md) | example: 0.0045 | sync | List recently modified public procurement tenders from Ukraine with an optional row count limit. |
| [`gov-contracts/ua-tender-detail`](../models/gov-contracts/ua-tender-detail.md) | example: 0.002396 | sync | Look up detailed procurement information for a single Ukrainian Prozorro tender by its 32-character internal… |
| [`gov-contracts/ua-tenders`](../models/gov-contracts/ua-tenders.md) | example: 0.028791 | sync | Search Ukrainian public tenders on Prozorro by keyword, buyer name, or notice ID. Returns procurement details… |
| [`gov-contracts/uk-tenders`](../models/gov-contracts/uk-tenders.md) | example: 0.024 | sync | Search UK public procurement notices from Contracts Finder by keyword, date range, or procurement stage. |
| [`gov-contracts/us-agencies`](../models/gov-contracts/us-agencies.md) | example: 0.003 | sync | List top-level United States federal agencies with their current fiscal year budget authority, obligations, and… |
| [`gov-contracts/us-grant-detail`](../models/gov-contracts/us-grant-detail.md) | example: 0.001437 | sync | Get comprehensive details for a specific United States federal funding opportunity using its opportunity identifier or… |
| [`gov-contracts/us-grants`](../models/gov-contracts/us-grants.md) | example: 0.019188 | sync | Search federal funding opportunities from Grants.gov using keywords, agency codes, funding categories, and opportunity… |
| [`gov-contracts/us-spending-by-agency`](../models/gov-contracts/us-spending-by-agency.md) | example: 0.024 | sync | List federal award totals aggregated by awarding agency across optional date ranges, categories, and keyword filters. |
| [`gov-contracts/us-spending-by-industry`](../models/gov-contracts/us-spending-by-industry.md) | example: 0.024 | sync | List total United States federal contract spending aggregated by NAICS industry code. Filter results by award… |
| [`gov-contracts/us-spending-by-product`](../models/gov-contracts/us-spending-by-product.md) | example: 0.024 | sync | List total federal contract spending aggregated and ranked by Product and Service Code for specified date ranges or… |
| [`gov-contracts/us-spending-by-state`](../models/gov-contracts/us-spending-by-state.md) | example: 0.067188 | sync | Get federal award totals, population counts, and per-capita spending figures across US states and territories. |
| [`gov-contracts/us-spending-trend`](../models/gov-contracts/us-spending-trend.md) | example: 0.016791 | sync | Get US federal spending totals aggregated by fiscal quarter, month, or fiscal year. Filter results by award category,… |
| [`gov-contracts/us-top-recipients`](../models/gov-contracts/us-top-recipients.md) | example: 0.024 | sync | List companies and institutions ranked by total federal award amounts for a chosen date range and award category. |
| [`graded-cards/graded-cert`](../models/graded-cards/graded-cert.md) | ~0.00338 | sync | Look up trading card details, grades, population counts, valuation estimates, and recent sales by certificate number… |
| [`graded-cards/population`](../models/graded-cards/population.md) | ~0.00338 | sync | Get graded card population counts, gem rates, and grade distributions across grading companies using a card ID. |
| [`graded-cards/population-search`](../models/graded-cards/population-search.md) | ~0.00225 | sync | Search graded trading cards across major grading services using descriptive text to find card identifiers, overall… |
| [`greenhouse/board`](../models/greenhouse/board.md) | ~0.01 | sync | To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with… |
| [`greenhouse/departments`](../models/greenhouse/departments.md) | ~0.01 | sync | To discover department ids for search or to see how openings spread across departments. |
| [`greenhouse/job`](../models/greenhouse/job.md) | ~0.01 | sync | When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or… |
| [`greenhouse/jobs`](../models/greenhouse/jobs.md) | ~0.01 | sync | Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the… |
| [`greenhouse/offices`](../models/greenhouse/offices.md) | ~0.01 | sync | To discover office ids for search or to see where an employer is hiring. |
| [`greenhouse/search`](../models/greenhouse/search.md) | ~0.01 | sync | When you need Greenhouse's own keyword search or a department/office filter, or the department of each post. |
| [`grokipedia/article`](../models/grokipedia/article.md) | example: 0.001791 | sync | Retrieve full text, table of contents, internal links, and external references for a Grokipedia page using its URL. |
| [`ground-travel/search`](../models/ground-travel/search.md) | ~0.00085 | sync | Search train and bus connections between European cities for a designated departure date. Returns scheduled operators,… |
| [`guba/post-detail`](../models/guba/post-detail.md) | example: 0.025001 | sync | Get complete text and engagement statistics for a single Eastmoney Guba forum post using its web link. |
| [`guba/stock-posts`](../models/guba/stock-posts.md) | example: 0.045 | sync | List user discussions and metrics from a specific Eastmoney Guba stock forum using a stock or index code. |
| [`hacker-news/ask-stories`](../models/hacker-news/ask-stories.md) | example: 0.00625 | sync | List the newest Ask HN submissions from Hacker News with engagement metrics and author details. |
| [`hacker-news/front-page`](../models/hacker-news/front-page.md) | example: 0.008166 | sync | List the stories currently ranked on the Hacker News front page along with their scores, submission URLs, and comment… |
| [`hacker-news/profile`](../models/hacker-news/profile.md) | ~0.0015 | sync | Get a Hacker News user's public profile by username - karma, bio, and account details as clean JSON. |
| [`hacker-news/search`](../models/hacker-news/search.md) | ~0.0015 | sync | Search Hacker News by keyword - matching stories with title, link, author, points, and comment count as clean JSON. |
| [`hacker-news/show-stories`](../models/hacker-news/show-stories.md) | example: 0.00625 | sync | List the newest Show HN posts on Hacker News with ranks, vote counts, links, and submission details using cursor-based… |
| [`hacker-news/story`](../models/hacker-news/story.md) | ~0.0015 | sync | Get a Hacker News story by id - title, link, author, points, and comment count as clean JSON. |
| [`hacker-news/story-comments`](../models/hacker-news/story-comments.md) | ~0.0015 | sync | List the comments on a Hacker News story by id - text, author, and timestamp as clean JSON. |
| [`hm/new-arrivals`](../models/hm/new-arrivals.md) | 0.03 / call | sync | Fetch new arrivals for a category. Returns recently added products with pricing and availability. Uses the same… |
| [`hm/product-detail`](../models/hm/product-detail.md) | 0.03 / call | sync | Fetch product details including pricing, availability, color variants, and images for a given article code or product… |
| [`hm/product-details-kr`](../models/hm/product-details-kr.md) | 0.03 / call | sync | Get full product details for a Korean H&M product including all color variants, size-level online availability, images… |
| [`hm/product-listing`](../models/hm/product-listing.md) | 0.03 / call | sync | Fetch paginated product listings for a specific category path. Returns product hits with pricing, images, swatches,… |
| [`hm/products-kr`](../models/hm/products-kr.md) | 0.03 / call | sync | List Korean H&M products by category path. Returns paginated products with Korean names, KRW prices, member prices,… |
| [`hm/related-products-kr`](../models/hm/related-products-kr.md) | 0.03 / call | sync | Get styling and pairing recommendations for a Korean H&M product. |
| [`hm/sale-products`](../models/hm/sale-products.md) | 0.03 / call | sync | Fetch sale/discounted products for a category. Returns products with both regular and discounted prices, discount… |
| [`hm/search-products`](../models/hm/search-products.md) | 0.03 / call | sync | Search for products by keyword. Returns matching products with pricing, images, facets, and pagination. Uses H&M's… |
| [`hm/search-products-kr`](../models/hm/search-products-kr.md) | 0.03 / call | sync | Search Korean H&M products by keyword. |
| [`hm/similar-items`](../models/hm/similar-items.md) | 0.03 / call | sync | Fetch similar product recommendations for a given article code. Returns multiple recommendation lists (style_with,… |
| [`hm/size-guide`](../models/hm/size-guide.md) | 0.03 / call | sync | Return the H&M size guide shown on a product page: measurement tables (chest, waist, hip, inside leg, etc. |
| [`hm/store-finder`](../models/hm/store-finder.md) | 0.03 / call | sync | Fetch physical H&M store locations in the US. Optionally filter by city name using case-insensitive substring… |
| [`home-depot/product`](../models/home-depot/product.md) | 0.015 / call | async | Get a Home Depot product by product ID: title, brand, model number, UPC, price, specifications, images, fulfillment… |
| [`home-depot/product-reviews`](../models/home-depot/product-reviews.md) | 0.015 / call | async | Get Home Depot product reviews by product ID: overall rating, ratings histogram, recommendation counts, and reviews… |
| [`home-depot/search`](../models/home-depot/search.md) | 0.015 / call | async | Search Home Depot products by keyword with price, brand, model number, rating, delivery and pickup availability,… |
| [`homes-com/search`](../models/homes-com/search.md) | 0.00015 / call | async | Get Homes.com listings from a search results URL with address, price, beds, baths, size and listing link. |
| [`hongguo/categories`](../models/hongguo/categories.md) | example: 0.002396 | sync | List genre categories for Hongguo short dramas, optionally filtered by production type such as live-action, animated,… |
| [`hongguo/category-series`](../models/hongguo/category-series.md) | example: 0.012 | sync | List Hongguo short drama series filtered by genre, production type, target audience, and release window. Returns… |
| [`hongguo/comment-replies`](../models/hongguo/comment-replies.md) | example: 0.012 | sync | List replies under a Hongguo series review or episode comment using its comment ID. Returns up to 20 replies per page… |
| [`hongguo/community-feed`](../models/hongguo/community-feed.md) | example: 0.045 | sync | List recommended community posts and fan-made videos from Hongguo Short Drama with optional content type filtering. |
| [`hongguo/community-video`](../models/hongguo/community-video.md) | example: 0.002396 | sync | Look up metadata and metrics for a single Hongguo fan-made video using its ID or community web link. |
| [`hongguo/community-videos`](../models/hongguo/community-videos.md) | example: 0.012 | sync | Retrieve fan-made videos from the Hongguo Short Drama community recommendation feed using optional pagination tokens. |
| [`hongguo/danmaku`](../models/hongguo/danmaku.md) | example: 0.012 | sync | List timed on-screen bullet comments for a specific episode of a Hongguo short drama series using its series ID or URL. |
| [`hongguo/danmaku-stats`](../models/hongguo/danmaku-stats.md) | example: 0.002396 | sync | Get bullet-comment counts, 30-second timeline distributions, and durations for a Hongguo short drama episode using a… |
| [`hongguo/episode-comments`](../models/hongguo/episode-comments.md) | example: 0.012 | sync | List viewer comments for a specific episode of a Hongguo short drama series using its series ID, website link, or app… |
| [`hongguo/episode-stats`](../models/hongguo/episode-stats.md) | example: 0.002396 | sync | Get engagement metrics, including like and comment counts, for a specific episode of a Hongguo drama series using a… |
| [`hongguo/episodes`](../models/hongguo/episodes.md) | example: 0.003583 | sync | Retrieve episode counts, completion status, and initial episode identifiers for a Hongguo short drama series using its… |
| [`hongguo/library-search`](../models/hongguo/library-search.md) | example: 0.045 | sync | Search Hongguo short dramas matching keywords across titles, cast names, and genre tags. Returns series metadata,… |
| [`hongguo/performer-profile`](../models/hongguo/performer-profile.md) | example: 0.002396 | sync | Get profile information and audience engagement metrics for a Hongguo Short Drama actor or director using their… |
| [`hongguo/performer-search`](../models/hongguo/performer-search.md) | example: 0.045 | sync | Search for Hongguo Short Drama performers and directors by name to retrieve profiles, engagement metrics, and notable… |
| [`hongguo/performer-works`](../models/hongguo/performer-works.md) | example: 0.012 | sync | List short drama series associated with a specific performer or director on Hongguo using their profile link or ID.… |
| [`hongguo/post`](../models/hongguo/post.md) | example: 0.025001 | sync | Retrieve content, engagement metrics, and referenced drama series for a specific Hongguo community post or video using… |
| [`hongguo/post-comments`](../models/hongguo/post-comments.md) | example: 0.025001 | sync | List comments on a Hongguo Short Drama community post or fan-made video using its post ID or web link. |
| [`hongguo/post-replies`](../models/hongguo/post-replies.md) | example: 0.025001 | sync | Fetch threaded replies under a specific comment on a Hongguo Short Drama post or fan-made video. Requires a comment ID… |
| [`hongguo/related-series`](../models/hongguo/related-series.md) | example: 0.012 | sync | List recommended short dramas related to a target series using a series ID, web link, or mobile share URL. |
| [`hongguo/release-calendar`](../models/hongguo/release-calendar.md) | example: 0.012 | sync | List upcoming short drama series from Hongguo's reservation chart sorted by expected release date, with an optional… |
| [`hongguo/search`](../models/hongguo/search.md) | example: 0.024 | sync | Search Hongguo short drama series by keyword and retrieve series metadata, heat scores, episode counts, and engagement… |
| [`hongguo/search-suggest`](../models/hongguo/search-suggest.md) | example: 0.002396 | sync | Get real-time autocomplete suggestions and related entities from the Hongguo search box for any given text prefix or… |
| [`hongguo/series-detail`](../models/hongguo/series-detail.md) | example: 0.002396 | sync | Retrieve metadata, performance metrics, episode counts, and cast information for a Hongguo short drama using its… |
| [`hongguo/series-index`](../models/hongguo/series-index.md) | example: 0.012 | sync | List all series on Hongguo with their identifiers, web links, and platform modification timestamps using cursor… |
| [`hongguo/series-reviews`](../models/hongguo/series-reviews.md) | example: 0.012 | sync | Retrieve user reviews, ratings, and engagement metrics for a Hongguo drama series using its series ID or web link. |
| [`hongguo/series-seasons`](../models/hongguo/series-seasons.md) | example: 0.045 | sync | List all available seasons of a Hongguo short drama series ordered by season number using any season ID or series link. |
| [`hongguo/toplist`](../models/hongguo/toplist.md) | example: 0.012 | sync | List top-ranking short drama series across Hongguo leaderboard categories such as hot, prestige, new, and bookmarked… |
| [`house-clerk/member`](../models/house-clerk/member.md) | ~0.01 | sync | You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile. |
| [`house-clerk/member-vote`](../models/house-clerk/member-vote.md) | ~0.01 | sync | Answering 'how did member X vote on roll call N of session S of the Cth Congress'. |
| [`house-clerk/members`](../models/house-clerk/members.md) | ~0.01 | sync | Finding a member's Bioguide ID by state or party, or enumerating a delegation. |
| [`house-clerk/vote`](../models/house-clerk/vote.md) | ~0.01 | sync | You know the congress, session and roll call number (for example from `votes` or from a… |
| [`house-clerk/votes`](../models/house-clerk/votes.md) | ~0.01 | sync | Finding roll call numbers (to pass to `vote` or `member_vote`) for a bill, a date range or a session; browsing what… |
| [`huggingface/card`](../models/huggingface/card.md) | ~0.01 | sync | The README model or dataset card of one repository at a revision: raw YAML front matter, markdown body, section… |
| [`huggingface/daily-papers`](../models/huggingface/daily-papers.md) | example: 0.045 | sync | List ranked daily academic papers from Hugging Face for a specified date or the latest issue. |
| [`huggingface/dataset`](../models/huggingface/dataset.md) | ~0.01 | sync | One dataset repository: canonical id, author, license(s), task categories, languages, size categories, 30-day and… |
| [`huggingface/datasets`](../models/huggingface/datasets.md) | ~0.01 | sync | Search and list datasets by free text, author, task category, language, license, size category and tags, sorted by… |
| [`huggingface/model`](../models/huggingface/model.md) | ~0.01 | sync | One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes,… |
| [`huggingface/models`](../models/huggingface/models.md) | ~0.01 | sync | Search and list models by free text, author, task (pipeline tag), library, language, license and tags, sorted by… |
| [`huggingface/search-spaces`](../models/huggingface/search-spaces.md) | example: 0.010791 | sync | Search public Hugging Face Spaces by keyword or author handle. Returns hosted application details including running… |
| [`huggingface/user-info`](../models/huggingface/user-info.md) | example: 0.025001 | sync | Look up profile metadata and asset statistics for a Hugging Face user or organization using an account handle or… |
| [`hunter/companies-find`](../models/hunter/companies-find.md) | 0.0049 / call | async | Look up a company's full profile — industry, size, location, tech stack — from its domain. |
| [`hunter/discover-ai`](../models/hunter/discover-ai.md) | 0.1 / call | async | Describe target companies in plain language; an AI picks the filters and runs the search. |
| [`hupu/board-threads`](../models/hupu/board-threads.md) | example: 0.045 | sync | List discussion threads from a designated Hupu board using its board slug or link. |
| [`hupu/thread-detail`](../models/hupu/thread-detail.md) | example: 0.025001 | sync | Get content, author information, and engagement statistics for a single Hupu forum thread using its URL or thread ID. |
| [`hupu/thread-replies`](../models/hupu/thread-replies.md) | example: 0.045 | sync | List paginated replies from a specific Hupu forum thread using its URL or thread ID. |
| [`huya/profile`](../models/huya/profile.md) | example: 0.001249 | sync | Look up profile information and live streaming status for a Huya streamer using their room ID or room link. |
| [`hybrid/video-data`](../models/hybrid/video-data.md) | 0.001 / call | sync | Parse a shared video link from Douyin, TikTok and other supported platforms and get the video details, author and… |
| [`hyperliquid/account`](../models/hyperliquid/account.md) | ~0.01 | sync | Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills… |
| [`hyperliquid/account-fills`](../models/hyperliquid/account-fills.md) | ~0.01 | sync | Trade and liquidation history for an address. |
| [`hyperliquid/account-funding`](../models/hyperliquid/account-funding.md) | ~0.01 | sync | Realized funding for a trader or vault. |
| [`hyperliquid/account-ledger`](../models/hyperliquid/account-ledger.md) | ~0.01 | sync | Money movements and liquidation ledger entries for an address. |
| [`hyperliquid/candles`](../models/hyperliquid/candles.md) | ~0.01 | sync | Price history for a coin from markets. |
| [`hyperliquid/exchange-stats`](../models/hyperliquid/exchange-stats.md) | ~0.01 | sync | A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right… |
| [`hyperliquid/funding-history`](../models/hyperliquid/funding-history.md) | ~0.01 | sync | Historical funding for a coin from markets. |
| [`hyperliquid/markets`](../models/hyperliquid/markets.md) | ~0.01 | sync | Start here to discover coin identifiers and read live funding and open interest. |
| [`hyperliquid/order-book`](../models/hyperliquid/order-book.md) | ~0.01 | sync | Current liquidity for a coin from markets. |
| [`hyperliquid/predicted-fundings`](../models/hyperliquid/predicted-fundings.md) | ~0.01 | sync | Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call. |
| [`hyperliquid/recent-trades`](../models/hyperliquid/recent-trades.md) | ~0.01 | sync | Latest prints for a coin from markets. |
| [`hyperliquid/vault`](../models/hyperliquid/vault.md) | ~0.01 | sync | Look up a vault such as HLP by its address. |
| [`ikea/availability`](../models/ikea/availability.md) | ~0.01 | sync | Per-store stock and home-delivery or click-and-collect availability of an IKEA article in any IKEA market on… |
| [`ikea/discover`](../models/ikea/discover.md) | ~0.01 | sync | Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com… |
| [`ikea/materials-care`](../models/ikea/materials-care.md) | ~0.01 | sync | Read component materials and care instructions of an IKEA product in any IKEA market on www.ikea.com… |
| [`ikea/product`](../models/ikea/product.md) | 0.00015 / call | async | Get one IKEA product by URL with name, price, images, dimensions, materials, rating and store stock when a store ID is… |
| [`ikea/reviews`](../models/ikea/reviews.md) | ~0.01 | sync | Read review excerpts embedded on an IKEA product page in any IKEA market on www.ikea.com (/{country}/{language}/… |
| [`ikea/safety-documents`](../models/ikea/safety-documents.md) | ~0.01 | sync | Read IKEA product safety warnings and links to assembly or care PDFs in any IKEA market on www.ikea.com… |
| [`ikea/search`](../models/ikea/search.md) | ~0.00085 | sync | Search IKEA's US store by keyword and get title, price, rating, and image for each product in one normalized response. |
| [`ikea/variants`](../models/ikea/variants.md) | ~0.01 | sync | Read source-linked color/style alternatives of an IKEA product in any IKEA market on www.ikea.com… |
| [`imdb/news-by-category-query`](../models/imdb/news-by-category-query.md) | 0.007143 / call | sync | Get IMDb news for a selected top, movie, TV, or celebrity category using language and country preferences. Use it to… |
| [`imdb/streaming-picks-query`](../models/imdb/streaming-picks-query.md) | 0.007143 / call | sync | Get IMDb streaming picks for Prime Video using selected language and country preferences. Use it to explore streaming… |
| [`imdb/title-awards-summary-query`](../models/imdb/title-awards-summary-query.md) | 0.007143 / call | sync | Get the IMDb awards summary for a title ID using selected language and country preferences. Use it to research a… |
| [`imdb/title-base-query`](../models/imdb/title-base-query.md) | 0.007143 / call | sync | Get base IMDb information for a title ID using selected language and country preferences. Use it to perform a… |
| [`imdb/title-box-office-summary`](../models/imdb/title-box-office-summary.md) | 0.007143 / call | sync | Get the IMDb box-office summary for a title ID using selected language and country preferences. Use it to research… |
| [`imdb/title-chart-rankings`](../models/imdb/title-chart-rankings.md) | 0.007143 / call | sync | Get the IMDb Top 250 movie or TV chart selected by ranking type using language and country preferences. Use it to… |
| [`imdb/title-countries-of-origin`](../models/imdb/title-countries-of-origin.md) | 0.007143 / call | sync | Get countries of origin associated with an IMDb title ID using selected language and country preferences. Use it to… |
| [`imdb/title-critics-review-summary-query`](../models/imdb/title-critics-review-summary-query.md) | 0.007143 / call | sync | Get the IMDb critics-review summary for a title ID using selected language and country preferences. Use it to review… |
| [`imdb/title-details-query`](../models/imdb/title-details-query.md) | 0.007143 / call | sync | Get IMDb title details for a title ID using selected language and country preferences. Use it to support detailed… |
| [`imdb/title-did-you-know-query`](../models/imdb/title-did-you-know-query.md) | 0.007143 / call | sync | Get IMDb 'Did You Know' information for a title ID using selected language and country preferences. Use it to research… |
| [`imdb/title-extended-details-query`](../models/imdb/title-extended-details-query.md) | 0.007143 / call | sync | Get extended IMDb details for a title ID using selected language and country preferences. Use it to enrich a title… |
| [`imdb/title-more-like-this-query`](../models/imdb/title-more-like-this-query.md) | 0.007143 / call | sync | Get IMDb titles similar to a specified title ID using selected language and country preferences. Use it to support… |
| [`imdb/title-plot-query`](../models/imdb/title-plot-query.md) | 0.007143 / call | sync | Get IMDb plot information for a title ID using selected language and country preferences. Use it to review a movie or… |
| [`imdb/title-redux-overview-query`](../models/imdb/title-redux-overview-query.md) | 0.007143 / call | sync | Get the IMDb Redux overview for a title ID using selected language and country preferences. Use it to obtain a… |
| [`imdb/title-release-expectation-query`](../models/imdb/title-release-expectation-query.md) | 0.007143 / call | sync | Get IMDb release-expectation information for a title ID using selected language and country preferences. Use it to… |

Page 13 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-12.md) · [Next page](api-14.md)
