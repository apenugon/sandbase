# SandBase data APIs · `instagram/v3/user-stories` to `linkedin/company-employees`

Page 13 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-12.md) · [Next page](api-14.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`instagram/v3/user-stories`](../models/instagram/v3/user-stories.md) | 0.008 / call | sync | Returns active Instagram stories posted by a user within the last 24 hours. Queries data using the target profile… |
| [`instagram/v3/user-tagged-posts`](../models/instagram/v3/user-tagged-posts.md) | 0.008 / call | sync | Returns a list of posts where a specified Instagram account is tagged by other users. Supports both forward and… |
| [`internet-archive/get-audio`](../models/internet-archive/get-audio.md) | ~0.01 | sync | After search_audio, or for a pasted archive.org/details/... |
| [`internet-archive/get-text`](../models/internet-archive/get-text.md) | ~0.01 | sync | After search_text, or for a pasted archive.org/details/... |
| [`internet-archive/search-audio`](../models/internet-archive/search-audio.md) | ~0.01 | sync | Find recordings on archive.org: "CC-BY field recordings of rain from radio aporee", "public-domain 78rpm jazz", "live… |
| [`internet-archive/search-collections`](../models/internet-archive/search-collections.md) | ~0.01 | sync | Discover where recordings live: "field recordings collections", "old-time radio", "netlabels". |
| [`internet-archive/search-text`](../models/internet-archive/search-text.md) | ~0.01 | sync | Find where words or a phrase appear inside scanned texts: "Melody Maker interview 1995 Oasis", "a review of a 1966… |
| [`iqair/city-air-quality`](../models/iqair/city-air-quality.md) | 0.01 / call | async | Full air quality details for a specific city including current conditions, pollutant breakdown with concentrations,… |
| [`iqair/live-city-ranking`](../models/iqair/live-city-ranking.md) | 0.01 / call | async | Real-time global city air quality rankings sorted by AQI descending. Returns up to 122 major cities with current AQI… |
| [`iqair/map-data`](../models/iqair/map-data.md) | 0.01 / call | async | Air quality station clusters for map visualization. Returns geographic clusters with aggregated AQI values and station… |
| [`iqair/world-air-quality`](../models/iqair/world-air-quality.md) | 0.01 / call | async | Global air quality overview returning the top 15 most polluted and top 15 cleanest major cities worldwide. Each city… |
| [`iqiyi/album`](../models/iqiyi/album.md) | 0.002084–0.01042 | sync | Search for iQIYI movies, series, and variety show albums using keywords, titles, or cast names. Returns localized… |
| [`iqiyi/album-episodes`](../models/iqiyi/album-episodes.md) | 0.002146 | sync | List episodes for an iQIYI show album, including episode titles, descriptions, durations, and streaming URLs. |
| [`iqiyi/hot-lists`](../models/iqiyi/hot-lists.md) | 0.011749 | sync | List trending titles across iQIYI search categories, including TV series, movies, and animations. Filter by category… |
| [`iqiyi/library`](../models/iqiyi/library.md) | 0.061791 | sync | List titles from the iQIYI catalog filtered by category, release year, access tier, and sorting preference. Returns… |
| [`iqiyi/search`](../models/iqiyi/search.md) | 0.002084–0.006252 | sync | Search iQIYI for videos matching keyword queries with optional filters for category, upload date, quality, and source… |
| [`iqiyi/search-suggest`](../models/iqiyi/search-suggest.md) | 0.0045 | sync | Search iQIYI for autocomplete suggestions and recommended video titles using a text query. |
| [`iqiyi/toplist`](../models/iqiyi/toplist.md) | 0.054 | sync | List ranked video titles from the iQIYI live popularity chart based on category and row count. |
| [`iqiyi/trending-searches`](../models/iqiyi/trending-searches.md) | 0.0045 | sync | List current trending search queries on iQIYI along with their ranks and click counts. An optional limit parameter… |
| [`iqiyi/video`](../models/iqiyi/video.md) | 0.002084 | sync | Get metadata, engagement metrics, cast listings, and series context for an iQIYI video using its playback URL. |
| [`iqiyi/video-heat`](../models/iqiyi/video-heat.md) | 0.001 | sync | Look up iQIYI popularity heat scores for specified video and album identifiers. |
| [`jd/item/comments`](../models/jd/item/comments.md) | 0.028571 / call | sync | Get paginated customer comments for a JD.com product by item ID, for buyer feedback and product quality research. |
| [`jd/item/description-images`](../models/jd/item/description-images.md) | 0.021429 / call | sync | Get the description images and product attributes of a JD.com product by item ID. |
| [`jd/item/detail`](../models/jd/item/detail.md) | 0.028571 / call | sync | Get a JD.com product by item ID: title, price, promotion price, brand, shop and images. |
| [`jd/item/price`](../models/jd/item/price.md) | 0.021429 / call | sync | Get current JD.com prices for up to 10 product IDs in one call; pass the IDs comma-separated. One call costs the same… |
| [`jd/search/items`](../models/jd/search/items.md) | 0.021429 / call | sync | Search JD.com products by keyword with item IDs, titles, images, categories and shop names, with page-based pagination. |
| [`jd/shop/items`](../models/jd/shop/items.md) | 0.028571 / call | sync | List products from a JD.com shop by shop ID, page by page, to collect item IDs for follow-up lookups. |
| [`jlcpcb/get-part`](../models/jlcpcb/get-part.md) | ~0.01 | sync | After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL. |
| [`jlcpcb/list-categories`](../models/jlcpcb/list-categories.md) | ~0.01 | sync | Discover category names and ids before a category search. |
| [`jlcpcb/search-parts`](../models/jlcpcb/search-parts.md) | ~0.01 | sync | Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a… |
| [`jlcpcb/suggest-parts`](../models/jlcpcb/suggest-parts.md) | ~0.01 | sync | Expand a partial part number or keyword before a search. |
| [`juejin/article-detail`](../models/juejin/article-detail.md) | 0.025001 | sync | Get full article content, metadata, and author information from Juejin using an article URL or ID. |
| [`juejin/articles`](../models/juejin/articles.md) | 0.021584 | sync | List recommended articles from Juejin's main feed with rank, engagement metrics, and author details using cursor-based… |
| [`juejin/comments`](../models/juejin/comments.md) | 0.025001 | sync | List comments from a Juejin article by providing the article URL or article ID. |
| [`juejin/search`](../models/juejin/search.md) | 0.024 | sync | Search Juejin articles by keyword with rankings, engagement metrics, and tag metadata. Supports sorting by relevance,… |
| [`justwatch/browse-titles`](../models/justwatch/browse-titles.md) | ~0.01 | sync | Catalog questions such as 'top Netflix movies in Germany' or 'what is streaming free in the UK'. |
| [`justwatch/new-titles`](../models/justwatch/new-titles.md) | ~0.01 | sync | 'What came to Netflix in the US today', 'what arrives on Apple TV next week'. |
| [`justwatch/providers`](../models/justwatch/providers.md) | ~0.01 | sync | To pick provider short names for browse_titles and new_titles, or to list a country's streaming services. |
| [`justwatch/search-titles`](../models/justwatch/search-titles.md) | ~0.01 | sync | Start here to find a title id (tm…/ts…) or to check IMDb/TMDB ids; use title_offers for several countries at once and… |
| [`justwatch/season-episodes`](../models/justwatch/season-episodes.md) | ~0.01 | sync | With a tss… season id from title_detail `seasons`. |
| [`justwatch/title-detail`](../models/justwatch/title-detail.md) | ~0.01 | sync | After search_titles, or with a pasted justwatch.com URL. |
| [`justwatch/title-offers`](../models/justwatch/title-offers.md) | ~0.01 | sync | The issue's core question: where can this movie or show be watched, per country. |
| [`kalshi/markets`](../models/kalshi/markets.md) | 0.02 / call | sync | Get Kalshi Markets from Kalshi. Returns the official Kalshi API response unchanged. |
| [`kalshi/markets-by-ticker`](../models/kalshi/markets-by-ticker.md) | 0.02 / call | sync | Get Market Price from Kalshi. Returns the official Kalshi API response unchanged. |
| [`kalshi/markets-orderbook`](../models/kalshi/markets-orderbook.md) | 0.02 / call | sync | Get Kalshi Market OrderBook from Kalshi. Returns the official Kalshi API response unchanged. |
| [`kalshi/trades`](../models/kalshi/trades.md) | 0.02 / call | sync | Get Kalshi Trades from Kalshi. Returns the official Kalshi API response unchanged. |
| [`kbb/lease-deals`](../models/kbb/lease-deals.md) | 0.01 / call | async | Retrieve the current '10 Best Lease Deals Around $200' editorial list from Kelley Blue Book in one round trip. Each… |
| [`kbb/obd-codes`](../models/kbb/obd-codes.md) | 0.01 / call | async | Retrieve OBD-II diagnostic trouble code descriptions from KBB. Currently supports powertrain (P) codes only. |
| [`kbb/years`](../models/kbb/years.md) | 0.01 / call | async | Retrieve all available vehicle model years from Kelley Blue Book in one round trip. Returns an array of integer years… |
| [`keeta/restaurants`](../models/keeta/restaurants.md) | 0.045 | sync | List restaurants and shops offering delivery on Keeta across supported regions by address coordinates or city center. |
| [`kickstarter/get-project`](../models/kickstarter/get-project.md) | ~0.01 | sync | Full detail, reward tiers and add-ons for a project found with search_projects or suggest_projects, or from a pasted… |
| [`kickstarter/get-project-stats`](../models/kickstarter/get-project-stats.md) | ~0.01 | sync | Refresh backers and pledged totals for a known project without re-reading the full page. |
| [`kickstarter/list-categories`](../models/kickstarter/list-categories.md) | ~0.01 | sync | Find category ids and tag slugs for search_projects. |
| [`kickstarter/search-locations`](../models/kickstarter/search-locations.md) | ~0.01 | sync | Turn a city or region name into a `woe_id` before filtering search_projects by location. |
| [`kickstarter/search-projects`](../models/kickstarter/search-projects.md) | ~0.01 | sync | Discover projects before fetching one with get_project. |
| [`kickstarter/suggest-projects`](../models/kickstarter/suggest-projects.md) | ~0.01 | sync | Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery. |
| [`kleinanzeigen/search`](../models/kleinanzeigen/search.md) | 0.012687 | sync | Search classified advertisements on Kleinanzeigen using keywords, categories, locations, and price ranges. Returns… |
| [`korea-law/law`](../models/korea-law/law.md) | ~0.004 | sync | Quoting or checking what a Korean law says, now or on a past date. |
| [`korea-law/search`](../models/korea-law/search.md) | ~0.002 | sync | Finding a Korean law's exact title or id from a keyword, or browsing laws on a topic. |
| [`korea-law/versions`](../models/korea-law/versions.md) | ~0.002 | sync | Tracing how a Korean law changed, or getting the id of an older or upcoming version. |
| [`kroger/product`](../models/kroger/product.md) | 0.00015 / call | async | Get one Kroger grocery product by URL with title, price, size, images and store availability; pass a store ID for… |
| [`kroger/search`](../models/kroger/search.md) | 0.00015 / call | async | Search Kroger grocery products by keyword with price, size and product URL; pass a store ID for local pricing and stock. |
| [`kuaishou/app/brand-top-list`](../models/kuaishou/app/brand-top-list.md) | 0.001 / call | sync | Returns top brand rankings and related live stream links from Kuaishou. Allows filtering ranking data by sub-tab… |
| [`kuaishou/app/generate-share-link`](../models/kuaishou/app/generate-share-link.md) | 0.001 / call | sync | Generates a shareable URL for Kuaishou application content using a specified object identifier. Returns share link… |
| [`kuaishou/app/hot-board-categories`](../models/kuaishou/app/hot-board-categories.md) | 0.001 / call | sync | Returns the active list of hot board categories available in the Kuaishou app. Use this endpoint to inspect category… |
| [`kuaishou/app/hot-board-detail`](../models/kuaishou/app/hot-board-detail.md) | 0.001 / call | sync | Returns trending topics and search keywords from Kuaishou hot boards based on the specified board identifier and board… |
| [`kuaishou/app/hot-search-person`](../models/kuaishou/app/hot-search-person.md) | 0.001 / call | sync | Returns the current Kuaishou hot search person board rankings. Delivers real-time trending individuals and popular… |
| [`kuaishou/app/live-top-list`](../models/kuaishou/app/live-top-list.md) | 0.001 / call | sync | Returns ranking information for trending streams on Kuaishou. Accepts optional tab parameters to filter leaderboards… |
| [`kuaishou/app/music-ranking`](../models/kuaishou/app/music-ranking.md) | 0.001 / call (free quota) | sync | Returns ranked music tracks on Kuaishou, including track IDs, titles, hot counts, and audio URLs. Supports filtering… |
| [`kuaishou/app/one-user-v2`](../models/kuaishou/app/one-user-v2.md) | 0.01 / call | sync | Returns profile details and personal entrance configurations for a specific Kuaishou account using the target user… |
| [`kuaishou/app/one-video`](../models/kuaishou/app/one-video.md) | 0.001 / call (free quota) | sync | Returns detailed video metadata for a single Kuaishou video post using its photo identifier. Query by video ID to… |
| [`kuaishou/app/one-video-by-url`](../models/kuaishou/app/one-video-by-url.md) | 0.001 / call | sync | Returns video and photo information for a single Kuaishou post using its shared link. Input the full share URL to… |
| [`kuaishou/app/search-comprehensive`](../models/kuaishou/app/search-comprehensive.md) | 0.01 / call | sync | Returns aggregated search feeds across videos and users on Kuaishou, with filtering options for duration, sort order,… |
| [`kuaishou/app/search-image`](../models/kuaishou/app/search-image.md) | 0.01 / call | sync | Searches Kuaishou image posts matching a specified search term. Returns feed details including captions, engagement… |
| [`kuaishou/app/search-live`](../models/kuaishou/app/search-live.md) | 0.01 / call | sync | Searches Kuaishou livestreams using a specified search term. Returns matching active broadcast rooms with cursor… |
| [`kuaishou/app/search-music`](../models/kuaishou/app/search-music.md) | 0.01 / call | sync | Searches for Kuaishou music tracks by song name or artist keyword. Returns matched audio results with support for… |
| [`kuaishou/app/search-user-v2`](../models/kuaishou/app/search-user-v2.md) | 0.01 / call | sync | Searches for Kuaishou accounts matching a query term. Results can be filtered by gender and account relationship… |
| [`kuaishou/app/search-video-v2`](../models/kuaishou/app/search-video-v2.md) | 0.01 / call | sync | Searches for Kuaishou videos matching a designated keyword query. Returns matching video results with support for… |
| [`kuaishou/app/selection-feed`](../models/kuaishou/app/selection-feed.md) | 0.001 / call | sync | Returns the recommended selection feed from the Kuaishou app home page. The endpoint requires no parameters and… |
| [`kuaishou/app/shopping-top-list`](../models/kuaishou/app/shopping-top-list.md) | 0.001 / call (free quota) | sync | Returns ranked shopping live streams and top product leaderboards from Kuaishou. Filter results by specific sub-tab… |
| [`kuaishou/app/user-hot-post`](../models/kuaishou/app/user-hot-post.md) | 0.001 / call | sync | Returns popular posts from a specified Kuaishou user profile, including captions and interaction metrics such as… |
| [`kuaishou/app/user-live-info`](../models/kuaishou/app/user-live-info.md) | 0.001 / call (free quota) | sync | Returns broadcast information and stream status for a specified Kuaishou account. Requests target a creator profile… |
| [`kuaishou/app/user-post-v2`](../models/kuaishou/app/user-post-v2.md) | 0.01 / call | sync | Retrieves a list of video feeds posted by a specific Kuaishou user. Supports sorting by latest or hot posts and… |
| [`kuaishou/app/video-comment`](../models/kuaishou/app/video-comment.md) | 0.001 / call (free quota) | sync | Returns comment records for a specified Kuaishou video, including author metadata and like counts. Supports pagination… |
| [`kuaishou/app/video-sub-comments`](../models/kuaishou/app/video-sub-comments.md) | 0.001 / call | sync | Returns sub comments and replies under a root comment for a Kuaishou video. Supports pagination using a cursor and… |
| [`kuaishou/app/videos-batch`](../models/kuaishou/app/videos-batch.md) | 0.04 / call | sync | Retrieves video details for multiple Kuaishou posts in a single request. Specify comma-separated photo IDs to look up… |
| [`kuaishou/search-user`](../models/kuaishou/search-user.md) | 0.014286 / call | sync | Search public Kuaishou user accounts by keyword with page-number pagination. Use it to discover relevant creators or… |
| [`kuaishou/search-video`](../models/kuaishou/search-video.md) | 0.014286 / call | sync | Search public Kuaishou videos by keyword with cursor-based pagination. Use it to discover relevant videos and continue… |
| [`kuaishou/user-detail`](../models/kuaishou/user-detail.md) | 0.014286 / call | sync | Get the public profile for a Kuaishou user identified by user ID. Use it to inspect an account found through user or… |
| [`kuaishou/user-video-list`](../models/kuaishou/user-video-list.md) | 0.014286 / call | sync | Get public videos published by a Kuaishou user, with optional cursor-based pagination. Use it to review a creator's… |
| [`kuaishou/web/generate-share-short-url`](../models/kuaishou/web/generate-share-short-url.md) | 0.001 / call | sync | Returns a shareable short URL for a specified Kuaishou video or photo post. Supply the target post identifier using… |
| [`kuaishou/web/get-user-id`](../models/kuaishou/web/get-user-id.md) | 0.001 / call | sync | Resolves a Kuaishou user ID from a provided user share link. Useful for extracting internal profile identifiers from… |
| [`kuaishou/web/hot-list-v1`](../models/kuaishou/web/hot-list-v1.md) | 0.001 / call | sync | Returns the current trending hot list from Kuaishou Web. It delivers trending topics and popular content rankings… |
| [`kuaishou/web/hot-list-v2`](../models/kuaishou/web/hot-list-v2.md) | 0.001 / call | sync | Returns current trending search rankings and hot topics on Kuaishou web. Supports selecting different ranking boards… |
| [`kuaishou/web/one-video`](../models/kuaishou/web/one-video.md) | 0.002 / call | sync | Returns detailed metadata for a single Kuaishou video post using shared link content. Note that photo-only posts are… |
| [`kuaishou/web/one-video-by-url`](../models/kuaishou/web/one-video-by-url.md) | 0.002 / call | sync | Retrieves video manifest data and streaming representation details for a specific Kuaishou post using its web link.… |
| [`kuaishou/web/one-video-comment`](../models/kuaishou/web/one-video-comment.md) | 0.002 / call | sync | Returns root comments for a specified Kuaishou video, including author details, content, and like counts. Queries… |
| [`kuaishou/web/one-video-sub-comment`](../models/kuaishou/web/one-video-sub-comment.md) | 0.01 / call | sync | Returns sub-comments and replies for a specific comment on a Kuaishou video. Requires the video ID and root comment ID… |
| [`kuaishou/web/one-video-v2`](../models/kuaishou/web/one-video-v2.md) | 0.002 / call | sync | Retrieves video streaming manifests and media details for a specific Kuaishou video using its unique identifier. |
| [`kuaishou/web/user-collect`](../models/kuaishou/web/user-collect.md) | 0.01 / call | sync | Retrieves the list of collected or favorited items for a specified Kuaishou account. Supports pagination through… |
| [`kuaishou/web/user-info`](../models/kuaishou/web/user-info.md) | 0.002 / call (free quota) | sync | Returns public profile information for a specified Kuaishou web user. Supply the target user identifier to retrieve… |
| [`kuaishou/web/user-live-replay`](../models/kuaishou/web/user-live-replay.md) | 0.01 / call | sync | Returns recorded stream replay data for a specified Kuaishou user. The endpoint accepts a user identifier and an… |
| [`leboncoin/listing`](../models/leboncoin/listing.md) | ~0.004 | sync | Checking one listing found with search or pasted as a leboncoin.fr/ad/ URL: is it still online, and its price,… |
| [`leboncoin/search`](../models/leboncoin/search.md) | ~0.004 | sync | Finding second-hand goods, used cars, homes to buy or rent, commercial premises or businesses for sale in France,… |
| [`lemmy/comment-detail`](../models/lemmy/comment-detail.md) | 0.001 | sync | Get metadata and content for a single Lemmy comment using its ID or link. Returns the comment text, vote scores, reply… |
| [`lemmy/comment-replies`](../models/lemmy/comment-replies.md) | 0.004791 | sync | Get a Lemmy comment and its nested replies up to eight levels deep using a comment ID or link. |
| [`lemmy/comments`](../models/lemmy/comments.md) | 0.002084–0.04168 | sync | List comments from posts within a specified Lemmy community. It accepts a community name and optional parameters for… |
| [`lemmy/communities`](../models/lemmy/communities.md) | 0.006 | sync | List communities discovered or hosted by a Lemmy instance with engagement statistics and metadata. Filter by scope and… |
| [`lemmy/community`](../models/lemmy/community.md) | 0.002084–0.02084 | sync | List posts from a specified Lemmy community with sorting and pagination options. Accepts community names or… |
| [`lemmy/community-detail`](../models/lemmy/community-detail.md) | 0.001 | sync | Look up metadata, membership stats, and moderation rosters for a specific Lemmy community using its handle and server… |
| [`lemmy/federated-instances`](../models/lemmy/federated-instances.md) | 0.012605 | sync | List the servers that a Lemmy instance links to or blocks, with filtering options for domain keywords. |
| [`lemmy/feed`](../models/lemmy/feed.md) | 0.002084–0.01042 | sync | List posts from a Lemmy instance feed with options to filter by sort order and score time window. |
| [`lemmy/post-comments`](../models/lemmy/post-comments.md) | 0.004188 | sync | List comments on a specific Lemmy post, including replies, author profiles, and vote counts. Requires a post ID or… |
| [`lemmy/post-detail`](../models/lemmy/post-detail.md) | 0.001 | sync | Get detailed information about an individual Lemmy post, including vote counts, community data, author metadata, and… |
| [`lemmy/profile`](../models/lemmy/profile.md) | 0.001 | sync | Look up account metadata for a Lemmy user, including bio, activity counts, and recent posts and comments. Requires a… |
| [`lemmy/search`](../models/lemmy/search.md) | 0.002084–0.02084 | sync | Search Lemmy posts across federated instances by keyword. Returns matching posts with engagement metrics, community… |
| [`lemmy/user-comments`](../models/lemmy/user-comments.md) | 0.004188 | sync | List comments submitted by a specified Lemmy user across federated communities. Takes a username with its server or a… |
| [`lemmy/user-posts`](../models/lemmy/user-posts.md) | 0.006 | sync | List submissions submitted by a specific Lemmy user across federated instances. Accepts a username or profile URL and… |
| [`lemon8/app/discover-banners`](../models/lemon8/app/discover-banners.md) | 0.001 / call | sync | Returns the current promotional and featured banners displayed on the Lemon8 discover page. Applications can use this… |
| [`lemon8/app/discover-tab`](../models/lemon8/app/discover-tab.md) | 0.001 / call | sync | Returns the main content featured on the Lemon8 discover tab. Retrieve trending recommendations and highlighted posts… |
| [`lemon8/app/discover-tab-information-tabs`](../models/lemon8/app/discover-tab-information-tabs.md) | 0.001 / call | sync | Returns the Editor's Picks and discover tab information from the Lemon8 mobile app. Use this endpoint to inspect… |
| [`lemon8/app/hot-search-keywords`](../models/lemon8/app/hot-search-keywords.md) | 0.001 / call | sync | Returns trending search keywords and topics currently popular on Lemon8. Call this endpoint to track real-time user… |
| [`lemon8/app/item-id`](../models/lemon8/app/item-id.md) | 0.001 / call | sync | Resolves a Lemon8 share URL into its canonical post ID. Accepts both long and short sharing links copied from the web… |
| [`lemon8/app/item-ids`](../models/lemon8/app/item-ids.md) | 0.001 / call | sync | Batch resolves Lemon8 post IDs from shared URLs. Accepts an array of share links and returns corresponding post IDs… |
| [`lemon8/app/post-comment-list`](../models/lemon8/app/post-comment-list.md) | 0.001 / call (free quota) | sync | Retrieves the list of comments for a specific Lemon8 post. Requires the post item ID, group ID, and media ID with… |
| [`lemon8/app/post-detail`](../models/lemon8/app/post-detail.md) | 0.001 / call | sync | Returns detailed information for a specified Lemon8 post using its unique post ID. Retrieve post metadata and content… |
| [`lemon8/app/search`](../models/lemon8/app/search.md) | 0.001 / call (free quota) | sync | Search Lemon8 posts and users by keyword: post titles, content, authors, images and engagement, with Top and other… |
| [`lemon8/app/topic-info`](../models/lemon8/app/topic-info.md) | 0.001 / call | sync | Returns detailed information and background visual assets for a specific Lemon8 topic using its unique forum identifier. |
| [`lemon8/app/topic-post-list`](../models/lemon8/app/topic-post-list.md) | 0.001 / call (free quota) | sync | Returns posts under a specific topic or hashtag on Lemon8. Requires the topic category ID, category parameter, and… |
| [`lemon8/app/user-follower-list`](../models/lemon8/app/user-follower-list.md) | 0.001 / call | sync | Returns the followers list for a specified Lemon8 user. Accepts a user identifier and an optional pagination cursor to… |
| [`lemon8/app/user-following-list`](../models/lemon8/app/user-following-list.md) | 0.001 / call | sync | Returns the list of accounts followed by a specified Lemon8 user. Accepts a user identifier and supports cursor-based… |
| [`lemon8/app/user-id`](../models/lemon8/app/user-id.md) | 0.001 / call | sync | Returns a Lemon8 user ID extracted from a user profile share link. Input supports long or short sharing URLs copied… |
| [`lemon8/app/user-ids`](../models/lemon8/app/user-ids.md) | 0.001 / call | sync | Resolves Lemon8 user identifiers in batch from shared profile links. Accepts an array of up to 10 share links per… |
| [`lemon8/app/user-profile`](../models/lemon8/app/user-profile.md) | 0.001 / call | sync | Returns profile information for a specified Lemon8 user. The query requires a unique user identifier. |
| [`levels-fyi/company-benefits`](../models/levels-fyi/company-benefits.md) | 0.01 / call | async | Retrieve benefits and perks data for a specific company including benefit categories, descriptions, field values, and… |
| [`levels-fyi/company-overview`](../models/levels-fyi/company-overview.md) | 0.01 / call | async | Retrieve a company profile overview including full company details (name, description, industry, ticker, HQ location,… |
| [`levels-fyi/h1b-salaries`](../models/levels-fyi/h1b-salaries.md) | 0.01 / call | async | Retrieve paginated H-1B visa salary records for a given year, sorted by date descending. Each record includes company,… |
| [`levels-fyi/internship-salaries`](../models/levels-fyi/internship-salaries.md) | 0.01 / call | async | Retrieve internship salary data across all companies. Returns the full dataset including monthly and hourly pay,… |
| [`levels-fyi/job-families`](../models/levels-fyi/job-families.md) | 0.01 / call | async | Retrieve the full directory of job titles and families organized as a flat list. Each job family includes slug, name,… |
| [`levels-fyi/jobs`](../models/levels-fyi/jobs.md) | ~0.00085 | sync | Search Levels.fyi job listings by title or keyword and get each job with its salary range and estimated total… |
| [`levels-fyi/popular-companies`](../models/levels-fyi/popular-companies.md) | 0.01 / call | async | Retrieve a list of popular companies from the Levels.fyi directory with their slugs and salary page URLs. Returns… |
| [`levels-fyi/salary-summary-md`](../models/levels-fyi/salary-summary-md.md) | 0.01 / call | async | Retrieve an aggregate salary summary in Markdown format for a given company and optional job family. Includes median… |
| [`linkedin/ad`](../models/linkedin/ad.md) | ~0.0012 | sync | Look up a single LinkedIn Ad Library ad by URL and get the advertiser, headline, creative text, format, CTA,… |
| [`linkedin/ads`](../models/linkedin/ads.md) | ~0.0331 | sync | Search the LinkedIn Ad Library by search URL and list the matching ads (advertiser, creative text, format). |
| [`linkedin/ads-search`](../models/linkedin/ads-search.md) | ~0.0012 | sync | Search the LinkedIn Ad Library by company or keyword and list matching ads (advertiser, headline, creative text,… |
| [`linkedin/article`](../models/linkedin/article.md) | ~0.00569 | sync | Read a public LinkedIn article or newsletter issue by URL, including its full body text, author, publication time, and… |
| [`linkedin/comment-reactions`](../models/linkedin/comment-reactions.md) | ~0.0026 | sync | List who reacted to a comment on a LinkedIn post - reactor name, profile URL, job title, and reaction type, 100 per… |
| [`linkedin/comment-replies`](../models/linkedin/comment-replies.md) | ~0.0026 | sync | List up to the 10 newest replies to a comment on a LinkedIn post - reply text, replier name/URL/job title, timestamps,… |
| [`linkedin/company`](../models/linkedin/company.md) | ~0.0011 | sync | Fetch a full LinkedIn company page by URL: name, description, industry, employee count and range, follower count,… |
| [`linkedin/company-employees`](../models/linkedin/company-employees.md) | ~0.006 | sync | List the employees of a LinkedIn company by name or company URL, with optional job-title filtering. |

Page 13 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-12.md) · [Next page](api-14.md)
