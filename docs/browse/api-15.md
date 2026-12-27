# SandBase data APIs · `nasdaq/stock-earnings` to `oriane/youtube-profiles-search`

Page 15 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-14.md) · [Next page](api-16.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`nasdaq/stock-earnings`](../models/nasdaq/stock-earnings.md) | 0.01 / call | async | Earnings data for a stock: EPS history (previous and upcoming quarters with consensus vs actual) and upcoming earnings… |
| [`nasdaq/stock-financials`](../models/nasdaq/stock-financials.md) | 0.01 / call | async | Financial statements for a stock: Income Statement, Balance Sheet, Cash Flow, and Financial Ratios. Returns 4 periods… |
| [`nasdaq/stock-historical-quotes`](../models/nasdaq/stock-historical-quotes.md) | 0.01 / call | async | Historical OHLCV price data for a symbol. Without explicit date range, defaults to one year ending today. |
| [`nasdaq/stock-institutional-holdings`](../models/nasdaq/stock-institutional-holdings.md) | 0.01 / call | async | Institutional holdings data for a stock: ownership summary, active/new/sold-out position counts, and individual holder… |
| [`nasdaq/stock-news`](../models/nasdaq/stock-news.md) | 0.01 / call | async | Latest news headlines for a stock symbol. Returns articles where the symbol appears as primary or related symbol, with… |
| [`nasdaq/stock-quote`](../models/nasdaq/stock-quote.md) | 0.01 / call | async | Real-time quote for a single equity including last sale price, net change, percentage change, bid/ask, volume, 52-week… |
| [`nasdaq/stock-screener`](../models/nasdaq/stock-screener.md) | 0.01 / call | async | Screen stocks by exchange and market capitalization. Returns paginated results with symbol, name, last sale, change,… |
| [`nasdaq/stock-sec-filings`](../models/nasdaq/stock-sec-filings.md) | 0.01 / call | async | SEC filings for a stock symbol including 10-K, 10-Q, 8-K, and other filing types. Returns filing metadata with links… |
| [`naukri/company-jobs`](../models/naukri/company-jobs.md) | 0.002084–0.01042 | sync | List active job listings from a specific employer profile on Naukri or Naukrigulf using the company URL. |
| [`naukri/search`](../models/naukri/search.md) | 0.002084–0.008336 | sync | Search job listings on Naukri using keywords. Returns matching job postings with company names, locations, experience… |
| [`naver/ai-mode`](../models/naver/ai-mode.md) | 0.01 / call | sync | Get Naver's AI-generated answer for a query with the answer text, cited sources and follow-up token for continuing the… |
| [`naver/ai-overview`](../models/naver/ai-overview.md) | 0.015 / call | sync | Naver's AI-generated overview answer for a search query, with the cited sources. |
| [`naver/blog-get-blog`](../models/naver/blog-get-blog.md) | ~0.01 | sync | You have a blog_id and need the blog's identity, size or category numbers for list_blog_posts. |
| [`naver/blog-get-post`](../models/naver/blog-get-post.md) | ~0.01 | sync | You have a post URL or its blog_id and log_no (from search_posts or list_blog_posts) and need the exact title and text. |
| [`naver/blog-get-post-comments`](../models/naver/blog-get-post-comments.md) | ~0.01 | sync | You have blog_id and log_no and need reader comments; comment_count on get_post says whether there are any. |
| [`naver/blog-list-blog-posts`](../models/naver/blog-list-blog-posts.md) | ~0.01 | sync | You have a blog_id and want its recent posts or a category's posts. |
| [`naver/blog-search`](../models/naver/blog-search.md) | ~0.032 | sync | Search up to five enriched Naver blog results by keyword with stable cursor pagination: result rank, title, excerpt,… |
| [`naver/blog-search-blogs`](../models/naver/blog-search-blogs.md) | ~0.01 | sync | You know a blogger or blog name but not its blog_id. |
| [`naver/maps`](../models/naver/maps.md) | 0.01 / call | sync | Search places on Naver Maps by keyword around a location, with name, category, rating, reviews, address, phone and… |
| [`naver/place-detail`](../models/naver/place-detail.md) | ~0.01 | sync | After place_search, or with an id from a pcmap.place.naver.com / m.place.naver.com / map.naver.com/p/entry/place URL. |
| [`naver/place-photos`](../models/naver/place-photos.md) | ~0.01 | sync | Images of one place. |
| [`naver/place-review-stats`](../models/naver/place-review-stats.md) | ~0.01 | sync | Aggregate review signals for one place without paging the feed. |
| [`naver/place-visitor-reviews`](../models/naver/place-visitor-reviews.md) | ~0.01 | sync | The review feed of one place. |
| [`naver/search`](../models/naver/search.md) | 0.01 / call | sync | Get Naver web results for a query with organic results, news, blogs, knowledge panels and other Naver sections. |
| [`netease-music/album-detail`](../models/netease-music/album-detail.md) | 0.025001 | sync | Retrieve metadata, track listings, artist details, and engagement metrics for a NetEase Cloud Music album using its… |
| [`netease-music/artist-bio`](../models/netease-music/artist-bio.md) | 0.025001 | sync | Get the detailed biography, structured profile sections, and related topic articles for an artist on NetEase Cloud… |
| [`netease-music/artist-detail`](../models/netease-music/artist-detail.md) | 0.025001 | sync | Get profile information and top popular songs for a NetEase Cloud Music artist using their artist ID or profile URL. |
| [`netease-music/artist-list`](../models/netease-music/artist-list.md) | 0.045 | sync | List NetEase Cloud Music artists filtered by geographic region, artist type, and name initial. |
| [`netease-music/artist-mvs`](../models/netease-music/artist-mvs.md) | 0.045 | sync | List music videos released by a NetEase Cloud Music artist using their artist ID or profile link. |
| [`netease-music/artist-ranking`](../models/netease-music/artist-ranking.md) | 0.045 | sync | List the top 100 artists on NetEase Cloud Music for a selected geographic region. Accepts a target region parameter to… |
| [`netease-music/artist-songs`](../models/netease-music/artist-songs.md) | 0.045 | sync | List songs by a NetEase Cloud Music artist ordered by popularity or release time using an artist ID or profile URL. |
| [`netease-music/comment-replies`](../models/netease-music/comment-replies.md) | 0.014395 | sync | List replies under a specific comment on a NetEase Cloud Music song using the song ID and comment ID. |
| [`netease-music/comments`](../models/netease-music/comments.md) | 0.001–0.02 | sync | List comments, likes, and user details for any NetEase Cloud Music track using its song ID or URL. |
| [`netease-music/creator-playlists`](../models/netease-music/creator-playlists.md) | 0.045 | sync | List public playlists created and saved by a NetEase Cloud Music user using their user ID or profile link. The results… |
| [`netease-music/digital-album-sales`](../models/netease-music/digital-album-sales.md) | 0.045 | sync | Get daily rankings of best-selling digital albums and singles on NetEase Cloud Music with sales volumes and… |
| [`netease-music/episode-ranking`](../models/netease-music/episode-ranking.md) | 0.045 | sync | List the top 100 podcast episodes on NetEase Cloud Music without requiring any query parameters. Returns chart… |
| [`netease-music/featured-playlists`](../models/netease-music/featured-playlists.md) | 0.045 | sync | List editor-curated playlists from NetEase Cloud Music for all music or filtered by category. |
| [`netease-music/mv-detail`](../models/netease-music/mv-detail.md) | 0.025001 | sync | Retrieve metadata, performance metrics, and artist information for a specific NetEase Cloud Music video using its… |
| [`netease-music/mv-list`](../models/netease-music/mv-list.md) | 0.045 | sync | List music videos from NetEase Cloud Music with filters for artist region and video category, sorted by popularity or… |
| [`netease-music/mv-ranking`](../models/netease-music/mv-ranking.md) | 0.045 | sync | List ranked music videos from NetEase Cloud Music for all regions or a specific territory. Accepts an area filter and… |
| [`netease-music/new-albums`](../models/netease-music/new-albums.md) | 0.045 | sync | List newly released albums on NetEase Cloud Music filtered by regional market. Returns album titles, artists, record… |
| [`netease-music/new-songs`](../models/netease-music/new-songs.md) | 0.019022 | sync | List the 100 newest featured tracks on NetEase Cloud Music filtered by geographic area. Each entry includes track… |
| [`netease-music/playlist`](../models/netease-music/playlist.md) | 0.001–0.005 | sync | Retrieve tracks, rankings, and metadata from a NetEase Cloud Music playlist using its numeric ID or URL. |
| [`netease-music/playlist-tags`](../models/netease-music/playlist-tags.md) | 0.0045 | sync | List standard playlist category tags from NetEase Cloud Music, including popularity status and sorting ranks, with an… |
| [`netease-music/podcast-categories`](../models/netease-music/podcast-categories.md) | 0.0045 | sync | List podcast categories available on NetEase Cloud Music along with category identifiers, display names, and icon… |
| [`netease-music/podcast-detail`](../models/netease-music/podcast-detail.md) | 0.025001 | sync | Get metadata, host information, subscriber metrics, and category details for a specific NetEase Cloud Music podcast… |
| [`netease-music/podcast-episodes`](../models/netease-music/podcast-episodes.md) | 0.045 | sync | List episodes for a specific NetEase Cloud Music podcast with duration, play counts, and engagement metrics using a… |
| [`netease-music/podcast-ranking`](../models/netease-music/podcast-ranking.md) | 0.045 | sync | List the rising or most popular podcast charts from NetEase Cloud Music with heat scores and ranking history. |
| [`netease-music/popular-podcasts`](../models/netease-music/popular-podcasts.md) | 0.045 | sync | List popular podcasts on NetEase Cloud Music, including host details, category tags, episode counts, and play… |
| [`netease-music/search`](../models/netease-music/search.md) | 0.045 | sync | Search NetEase Cloud Music for songs, playlists, artists, and albums using text queries. Returns matching track and… |
| [`netease-music/similar-playlists`](../models/netease-music/similar-playlists.md) | 0.045 | sync | List public playlists recommended by NetEase Cloud Music for a target song ID or URL. Returns playlist metadata such… |
| [`netease-music/similar-songs`](../models/netease-music/similar-songs.md) | 0.045 | sync | List recommended similar tracks for a given NetEase Cloud Music song ID or song URL. Returns track metadata including… |
| [`netease-music/song-detail`](../models/netease-music/song-detail.md) | 0.025001 | sync | Get track metadata, album information, popularity metrics, and timestamped lyrics for a NetEase Cloud Music song ID or… |
| [`netease-music/song-facts`](../models/netease-music/song-facts.md) | 0.025001 | sync | Retrieve encyclopedia metadata, genre classifications, mood tags, and favorite counts for a track using its NetEase… |
| [`netease-music/top-artists`](../models/netease-music/top-artists.md) | 0.045 | sync | List the top 100 popular artists on NetEase Cloud Music along with their ranking, song counts, and album counts.… |
| [`netease-music/top-playlists`](../models/netease-music/top-playlists.md) | 0.045 | sync | List top-ranked and trending playlists on NetEase Cloud Music across all categories or filtered by a specific music… |
| [`netease-music/toplist`](../models/netease-music/toplist.md) | 0.001–0.005 | sync | Retrieve current music chart rankings, track metadata, and playlist performance metrics from NetEase Cloud Music using… |
| [`netease-music/toplist-catalog`](../models/netease-music/toplist-catalog.md) | 0.045 | sync | List official charts from NetEase Cloud Music, including play counts, subscriber counts, and preview tracks, filtered… |
| [`netease-music/trending-searches`](../models/netease-music/trending-searches.md) | 0.0045 | sync | List current trending search queries on NetEase Cloud Music with their ranks and popularity heat scores. Accepts an… |
| [`newegg/open-box`](../models/newegg/open-box.md) | ~0.01 | sync | Open-box availability on Newegg US for a model number or product keywords: the retailer's Open Box facet, only… |
| [`newegg/product`](../models/newegg/product.md) | ~0.01 | sync | Live price and stock for one Newegg US item number (N82E16814932771, 14-932-771, open-box variant 14-932-771R, or… |
| [`newegg/reviews`](../models/newegg/reviews.md) | ~0.01 | sync | Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display… |
| [`newegg/search`](../models/newegg/search.md) | ~0.01 | sync | Search Newegg US by model number, SKU-like keyword or product name. |
| [`nextdoor/business`](../models/nextdoor/business.md) | ~0.00242 | sync | Fetch one Nextdoor business page by its slug, with phone, email, website, and street address. |
| [`nextdoor/search`](../models/nextdoor/search.md) | ~0.0648 | sync | Search local businesses on Nextdoor by city and category to retrieve contact details, physical addresses, and profile… |
| [`nike/availability`](../models/nike/availability.md) | ~0.01 | sync | Stock bands per size for one style/color or a product family; no exact inventory counts. |
| [`nike/product`](../models/nike/product.md) | ~0.01 | sync | One known style/color or a nike.com/t/ product URL. |
| [`nike/review-summary`](../models/nike/review-summary.md) | ~0.01 | sync | Rating histogram and fit/comfort summary for a style; cheaper than paging reviews. |
| [`nike/reviews`](../models/nike/reviews.md) | ~0.01 | sync | One page of recent public reviews; use review_summary for the histogram, review_photos for images. |
| [`nike/search`](../models/nike/search.md) | ~0.01 | sync | Search Nike US products with query or browse path. |
| [`nike/suggestions`](../models/nike/suggestions.md) | ~0.01 | sync | Autocomplete or popular searches; call before search when the query is uncertain. |
| [`nodeseek/category-posts`](../models/nodeseek/category-posts.md) | 0.001188 | sync | List posts from a specific NodeSeek category using its category slug or identifier. |
| [`nodeseek/comments`](../models/nodeseek/comments.md) | 0.001188 | sync | List replies from a NodeSeek post in chronological floor order using a post URL or post ID. |
| [`nodeseek/latest-posts`](../models/nodeseek/latest-posts.md) | 0.001188–0.00594 | sync | List the newest posts across NodeSeek in reverse chronological order with optional pagination. Each entry includes… |
| [`nodeseek/post-detail`](../models/nodeseek/post-detail.md) | 0.001188 | sync | Get detailed metadata and the full body text of a NodeSeek discussion thread using its URL or numerical ID. |
| [`nodeseek/profile`](../models/nodeseek/profile.md) | 0.009 | sync | Look up public profile metrics and account attributes for a NodeSeek user using their user identifier or space link. |
| [`npm/get-download-range`](../models/npm/get-download-range.md) | ~0.01 | sync | Chart or trend a package's downloads day by day; periods up to 18 months per request. |
| [`npm/get-downloads`](../models/npm/get-downloads.md) | ~0.01 | sync | Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range`… |
| [`npm/get-package`](../models/npm/get-package.md) | ~0.01 | sync | Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which… |
| [`npm/get-package-version`](../models/npm/get-package-version.md) | ~0.01 | sync | Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and… |
| [`npm/get-version-downloads`](../models/npm/get-version-downloads.md) | ~0.01 | sync | See which versions of a package are actually installed this week (major-version adoption, whether a deprecated line is… |
| [`npm/list-dependents`](../models/npm/list-dependents.md) | ~0.01 | sync | Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages`… |
| [`npm/list-owner-packages`](../models/npm/list-owner-packages.md) | ~0.01 | sync | List everything a maintainer or an organization posts; provide exactly one of `user` or `org`. |
| [`npm/search-packages`](../models/npm/search-packages.md) | ~0.01 | sync | Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250… |
| [`npm/suggest-packages`](../models/npm/suggest-packages.md) | ~0.01 | sync | Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages. |
| [`nvd/cve`](../models/nvd/cve.md) | ~0.01 | sync | You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected… |
| [`nvd/recent`](../models/nvd/recent.md) | ~0.01 | sync | Monitoring: what NVD published or changed recently, e.g. |
| [`nvd/search`](../models/nvd/search.md) | ~0.01 | sync | Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are… |
| [`odysee/category-videos`](../models/odysee/category-videos.md) | 0.018 | sync | List featured videos from Odysee channels organized by category and language. |
| [`odysee/channel-search`](../models/odysee/channel-search.md) | 0.018 | sync | Search Odysee channels matching a keyword to retrieve channel profiles, follower counts, and descriptions. Each query… |
| [`odysee/comments`](../models/odysee/comments.md) | 0.045 | sync | List comments and thread replies for an Odysee video using its unique video identifier. |
| [`odysee/livestreams`](../models/odysee/livestreams.md) | 0.018 | sync | List active live streams on Odysee sorted by current viewer count in descending order. Takes an optional page token to… |
| [`odysee/playlists`](../models/odysee/playlists.md) | 0.011749 | sync | List video playlists on Odysee filtered by channel username or topic tag, with support for trending, newest, and… |
| [`odysee/related-videos`](../models/odysee/related-videos.md) | 0.027 | sync | Get a list of up to 30 videos related to a target video using its ID and title. Results include video metadata,… |
| [`odysee/search`](../models/odysee/search.md) | 0.002084–0.006252 | sync | Search for videos on Odysee by keyword and retrieve metadata including channel details, durations, and view counts. |
| [`odysee/superchats`](../models/odysee/superchats.md) | 0.018 | sync | List tip-backed comments and hyperchats for an Odysee video using its video identifier. Returns comment text, author… |
| [`odysee/tag`](../models/odysee/tag.md) | 0.002084–0.02084 | sync | List content posts matching a specified tag from Odysee. Accepts a tag name with optional sort and pagination… |
| [`odysee/trending`](../models/odysee/trending.md) | 0.002084–0.006252 | sync | List currently trending videos on Odysee along with titles, channel information, durations, and tags. |
| [`odysee/user-live`](../models/odysee/user-live.md) | 0.001 | sync | Check whether an Odysee channel is currently broadcasting live using its handle, URL, or channel ID. Returns playback… |
| [`odysee/user-posts`](../models/odysee/user-posts.md) | 0.048–0.48 | sync | List content posts from a specified Odysee channel identifier. Returns item details such as video titles, view… |
| [`odysee/video`](../models/odysee/video.md) | 0.001 | sync | Look up metadata and channel information for a single Odysee video using its web link or LBRY address. |
| [`odysee/video-stream`](../models/odysee/video-stream.md) | 0.001 | sync | Get the direct media stream URL for an Odysee video using its web link or LBRY URI. |
| [`ofac/entity`](../models/ofac/entity.md) | ~0.01 | sync | You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record… |
| [`ofac/publications`](../models/ofac/publications.md) | ~0.01 | sync | Track when OFAC published list changes, or find the publication id of a change to fetch its delta. |
| [`ofac/record`](../models/ofac/record.md) | ~0.01 | sync | You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool… |
| [`ofac/records-changes`](../models/ofac/records-changes.md) | ~0.01 | sync | Apply OFAC's own change history publication by publication instead of diffing snapshots. |
| [`ofac/records-list`](../models/ofac/records-list.md) | ~0.01 | sync | Collect the whole SDN or Consolidated list record by record. |
| [`ofac/reference-lists`](../models/ofac/reference-lists.md) | ~0.01 | sync | Before filtering by program, or to map a program code or list name seen in a record. |
| [`ofac/search`](../models/ofac/search.md) | ~0.01 | sync | Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program /… |
| [`ofac/source-status`](../models/ofac/source-status.md) | ~0.01 | sync | Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the… |
| [`olx/product-detail`](../models/olx/product-detail.md) | 0.001791 | sync | Retrieve product attributes and availability status for a specific OLX Brazil classified listing using its page URL. |
| [`open-meteo/air-quality`](../models/open-meteo/air-quality.md) | 0.0001 / call | sync | Hourly air quality forecast for any coordinates: PM2.5, PM10, ozone, NO2, CO, dust, pollen and European/US AQI. |
| [`open-meteo/archive`](../models/open-meteo/archive.md) | 0.0001 / call | sync | Historical weather by coordinates and date range from the ERA5 reanalysis, back to 1940, with hourly and daily… |
| [`open-meteo/climate`](../models/open-meteo/climate.md) | 0.0001 / call | sync | Daily climate model projections to 2050 for any coordinates, from CMIP6 high-resolution models. |
| [`open-meteo/elevation`](../models/open-meteo/elevation.md) | 0.0001 / call | sync | Terrain elevation in meters for one or more coordinates, from a 90 m digital elevation model. |
| [`open-meteo/ensemble`](../models/open-meteo/ensemble.md) | 0.0001 / call | sync | Ensemble weather forecasts by coordinates with every member of a chosen model, for forecast uncertainty and… |
| [`open-meteo/flood`](../models/open-meteo/flood.md) | 0.0001 / call | sync | Daily river discharge forecast and history for any coordinates from the GloFAS flood model. |
| [`open-meteo/forecast`](../models/open-meteo/forecast.md) | 0.0001 / call | sync | Up to 16-day hourly, daily and current weather forecast by coordinates: temperature, precipitation, wind, cloud cover… |
| [`open-meteo/geocoding`](../models/open-meteo/geocoding.md) | 0.0001 / call | sync | Look up places by name and get coordinates, country, timezone, population and elevation for use with the weather APIs. |
| [`open-meteo/historical-forecast`](../models/open-meteo/historical-forecast.md) | 0.0001 / call | sync | Archived high-resolution weather model forecasts by coordinates and date range, as they were issued. |
| [`open-meteo/marine`](../models/open-meteo/marine.md) | 0.0001 / call | sync | Hourly and daily marine forecast by coordinates: wave height, direction and period, swell and ocean currents. |
| [`open-meteo/previous-runs`](../models/open-meteo/previous-runs.md) | 0.0001 / call | sync | Weather forecasts from earlier model runs for the same coordinates, to compare how forecasts changed day by day. |
| [`open-meteo/seasonal`](../models/open-meteo/seasonal.md) | 0.0001 / call | sync | Seasonal weather forecast up to several months ahead by coordinates, from the ECMWF seasonal model. |
| [`openai/moderations`](../models/openai/moderations.md) | 0 / call | sync | Classifies text and images for potentially harmful content with OpenAI's omni-moderation model. Returns a flag,… |
| [`opensanctions/get-dataset`](../models/opensanctions/get-dataset.md) | ~0.01 | sync | With a dataset name from list_datasets, search facets or an entity's data sources. |
| [`opensanctions/get-entity`](../models/opensanctions/get-entity.md) | ~0.01 | sync | After search_entities, with an entity_id. |
| [`opensanctions/list-datasets`](../models/opensanctions/list-datasets.md) | ~0.01 | sync | To discover dataset names for search_entities (datasets / scope) and get_dataset. |
| [`opensanctions/search-entities`](../models/opensanctions/search-entities.md) | ~0.01 | sync | Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q). |
| [`openstreetmap/changesets`](../models/openstreetmap/changesets.md) | ~0.01 | sync | See who edited an area recently and with which tools; auditing a local copy. |
| [`openstreetmap/element-history`](../models/openstreetmap/element-history.md) | ~0.01 | sync | Audit how an element changed over time, or find who last edited it. |
| [`openstreetmap/geocode`](../models/openstreetmap/geocode.md) | ~0.01 | sync | Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary… |
| [`openstreetmap/get-element`](../models/openstreetmap/get-element.md) | ~0.01 | sync | Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry. |
| [`openstreetmap/map-bbox`](../models/openstreetmap/map-bbox.md) | ~0.01 | sync | A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`. |
| [`openstreetmap/notes`](../models/openstreetmap/notes.md) | ~0.01 | sync | Find open data-quality reports in an area before or after importing it. |
| [`openstreetmap/reverse-geocode`](../models/openstreetmap/reverse-geocode.md) | ~0.01 | sync | You have a lat/lon and need the OSM object and address there. |
| [`opentable/reviews`](../models/opentable/reviews.md) | 0.01 / call | sync | Get diner reviews for a restaurant on OpenTable by restaurant ID, with overall and sub-ratings, text, date and diner… |
| [`opoint/search`](../models/opoint/search.md) | 0.06 / call | async | Search global news by keyword, phrase, or boolean query with filters. |
| [`opoint/search-advanced`](../models/opoint/search-advanced.md) | 0.06 / call | async | Search news with structured expression lines and typed filter ids. |
| [`opoint/search-by-ids`](../models/opoint/search-by-ids.md) | 0.06 / call | async | Fetch specific articles by their site and article id pairs. |
| [`opoint/search-headlines`](../models/opoint/search-headlines.md) | 0.06 / call | async | Search global news and return headlines only, without article text. |
| [`opoint/suggest`](../models/opoint/suggest.md) | 0 | async | Translate a country, site, language, or media name into a search filter id. |
| [`oriane/instagram-posts-search`](../models/oriane/instagram-posts-search.md) | ~0.42 | sync | Search Oriane's indexed Instagram posts, captions and engagement. |
| [`oriane/instagram-profile-lookup`](../models/oriane/instagram-profile-lookup.md) | ~0.084 | sync | Pass a canonical Instagram profile URL to look up account details in Oriane's index. |
| [`oriane/instagram-profiles-search`](../models/oriane/instagram-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed Instagram profiles, bios and follower counts. |
| [`oriane/tiktok-posts-search`](../models/oriane/tiktok-posts-search.md) | ~0.42 | sync | Search Oriane's indexed TikTok posts, captions and engagement. |
| [`oriane/tiktok-profile-lookup`](../models/oriane/tiktok-profile-lookup.md) | ~0.084 | sync | Pass a canonical TikTok profile URL to look up account details in Oriane's index. |
| [`oriane/tiktok-profiles-search`](../models/oriane/tiktok-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed TikTok profiles, bios and follower counts. |
| [`oriane/youtube-posts-search`](../models/oriane/youtube-posts-search.md) | ~0.42 | sync | Search Oriane's indexed YouTube posts, captions and engagement. |
| [`oriane/youtube-profile-lookup`](../models/oriane/youtube-profile-lookup.md) | ~0.084 | sync | Pass a canonical YouTube profile URL to look up account details in Oriane's index. |
| [`oriane/youtube-profiles-search`](../models/oriane/youtube-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed YouTube profiles, bios and follower counts. |

Page 15 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-14.md) · [Next page](api-16.md)
