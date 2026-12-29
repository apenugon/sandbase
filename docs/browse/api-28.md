# SandBase data APIs · `world-bank/indicators` to `yahoo/search`

Page 28 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-27.md) · [Next page](api-29.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`world-bank/indicators`](../models/world-bank/indicators.md) | ~0.01 | sync | Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database. |
| [`world-bank/metadata`](../models/world-bank/metadata.md) | ~0.01 | sync | Read the definition, license or methodology notes behind a series, or an economy's statistical profile. |
| [`world-bank/reference`](../models/world-bank/reference.md) | ~0.01 | sync | Find valid `topic_id`, `region`, `income_level` or `lending_type` codes. |
| [`world-bank/source-concepts`](../models/world-bank/source-concepts.md) | ~0.01 | sync | Before `concept_values` or `source_data` on an unfamiliar source. |
| [`world-bank/source-data`](../models/world-bank/source-data.md) | ~0.01 | sync | Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source. |
| [`world-bank/sources`](../models/world-bank/sources.md) | ~0.01 | sync | Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage. |
| [`x-rates/24h-percent-changes`](../models/x-rates/24h-percent-changes.md) | 0.03 / call | sync | Extracts the 'Percent Change in the Last 24 Hours' widget data for major currency pairs from the homepage. Returns ~8… |
| [`x-rates/convert-currency`](../models/x-rates/convert-currency.md) | 0.03 / call | sync | Performs a currency conversion from one currency to another for a given amount. Returns the converted value and a text… |
| [`x-rates/current-rates-table`](../models/x-rates/current-rates-table.md) | 0.03 / call | sync | Fetches the current exchange rates table for a given base currency against all other supported currencies. Returns… |
| [`x-rates/graph-data`](../models/x-rates/graph-data.md) | 0.03 / call | sync | Returns exchange rate trend data points for a currency pair for the current year, suitable for generating graphs. Each… |
| [`x-rates/historical-rates-table`](../models/x-rates/historical-rates-table.md) | 0.03 / call | sync | Fetches historical exchange rates for a base currency against all supported currencies on a specific date. The date… |
| [`x-rates/monthly-average`](../models/x-rates/monthly-average.md) | 0.03 / call | sync | Retrieves monthly average exchange rates for a specific currency pair for a given year. Returns up to 12 monthly data… |
| [`x-rates/supported-currencies`](../models/x-rates/supported-currencies.md) | 0.03 / call | sync | Retrieves the full list of supported currencies and their codes from x-rates.com. Returns approximately 54 currencies… |
| [`xe/all-rates`](../models/xe/all-rates.md) | 0.06 / call | sync | Get all mid-market exchange rates relative to USD. Returns a timestamp and a rates object mapping every supported… |
| [`xe/convert`](../models/xe/convert.md) | ~0.01 | sync | A single pair's current rate or a converted amount. |
| [`xe/convert-currency`](../models/xe/convert-currency.md) | 0.03 / call | sync | Convert a specific amount from source to target currency. Returns the same structure as get_live_exchange_rate with… |
| [`xe/currency-details`](../models/xe/currency-details.md) | 0.03 / call | sync | Get the ISO 2-letter country code associated with a specific currency. Useful for mapping currencies to their issuing… |
| [`xe/currency-profile`](../models/xe/currency-profile.md) | ~0.01 | sync | Reference facts about a currency. |
| [`xe/currency-symbols`](../models/xe/currency-symbols.md) | 0.03 / call | sync | Get metadata and classification for all supported currencies. Each currency includes flags for obsolete status, crypto… |
| [`xe/historical-chart-data`](../models/xe/historical-chart-data.md) | 0.03 / call | sync | Retrieve historical exchange rate data points for a currency pair. Returns multiple time-series batches at different… |
| [`xe/historical-table`](../models/xe/historical-table.md) | ~0.01 | sync | What a rate was on a given day, or a whole day's table. |
| [`xe/list-currencies`](../models/xe/list-currencies.md) | ~0.01 | sync | Discover valid codes and slugs before calling the other functions. |
| [`xe/live-exchange-rate`](../models/xe/live-exchange-rate.md) | 0.03 / call | sync | Get the live mid-market exchange rate for a specific currency pair. Computes the cross-rate from USD-based rates. When… |
| [`xe/live-rates`](../models/xe/live-rates.md) | ~0.01 | sync | Many rates against one base in one call. |
| [`xe/popular-currency-pairings`](../models/xe/popular-currency-pairings.md) | 0.03 / call | sync | Get popular currency pairings for a base currency with real-time rates and trend data including rate change,… |
| [`xe/rate-history`](../models/xe/rate-history.md) | ~0.01 | sync | Charting or trend analysis of one pair. |
| [`xianyu/channel-feed`](../models/xianyu/channel-feed.md) | example: 0.045 | sync | List items featured in specific Xianyu home-page category channels such as digital goods, fashion, or anime… |
| [`xianyu/home-feed`](../models/xianyu/home-feed.md) | example: 0.002979 | sync | List current recommended items from the Xianyu home feed, with an optional count limit. |
| [`xianyu/item/detail`](../models/xianyu/item/detail.md) | 0.028571 / call | sync | Get a Xianyu (Goofish) second-hand listing by item ID: title, price, description, images, seller and location. |
| [`xianyu/search-suggest`](../models/xianyu/search-suggest.md) | example: 0.0045 | sync | Get autocomplete suggestions displayed in the Xianyu search box for a specified keyword. |
| [`xianyu/search/items`](../models/xianyu/search/items.md) | 0.028571 / call | sync | Search Xianyu (Goofish) second-hand listings by keyword, sorted by activity, recency, seller credit or price. |
| [`xianyu/seller-info`](../models/xianyu/seller-info.md) | example: 0.004791 | sync | Get public profile details, reputation scores, and listing metrics for a specific Xianyu seller using their seller ID… |
| [`xianyu/seller-items`](../models/xianyu/seller-items.md) | example: 0.002979 | sync | List active items currently on sale for a specific Xianyu seller using their seller ID or profile URL. |
| [`xianyu/seller-reviews`](../models/xianyu/seller-reviews.md) | example: 0.024 | sync | List reviews received by a Xianyu seller along with author details, impression tags, and review tab counts using a… |
| [`xianyu/trending-searches`](../models/xianyu/trending-searches.md) | example: 0.001209 | sync | List current rotating suggested search keywords from the Xianyu search box alongside their rank order using an… |
| [`xiaohongshu/app-v2/creator-hot-inspiration-feed`](../models/xiaohongshu/app-v2/creator-hot-inspiration-feed.md) | 0.01 / call | sync | Retrieves creator center hot inspiration feed items with topic titles, popularity scores, and deeplinks. Supports… |
| [`xiaohongshu/app-v2/creator-inspiration-feed`](../models/xiaohongshu/app-v2/creator-inspiration-feed.md) | 0.01 / call | sync | Returns recommended inspiration feed items and trending topics from Xiaohongshu (RED). Supports cursor-based… |
| [`xiaohongshu/app-v2/image-note-detail`](../models/xiaohongshu/app-v2/image-note-detail.md) | 0.01 / call | sync | Returns detailed information for a Xiaohongshu image note. Queries accept a specific note identifier or a post sharing… |
| [`xiaohongshu/app-v2/note-comments`](../models/xiaohongshu/app-v2/note-comments.md) | 0.01 / call | sync | Get the comments on a Xiaohongshu note: comment text, time, likes, reply counts and location, with sorting and cursor… |
| [`xiaohongshu/app-v2/product-detail`](../models/xiaohongshu/app-v2/product-detail.md) | 0.01 / call | sync | Returns detailed product information for a specified SKU on Xiaohongshu (RED). Supply a product SKU identifier along… |
| [`xiaohongshu/app-v2/product-recommendations`](../models/xiaohongshu/app-v2/product-recommendations.md) | 0.01 / call | sync | Returns a list of recommended products based on a specified product SKU ID. Supports region-based filtering and cursor… |
| [`xiaohongshu/app-v2/product-review-overview`](../models/xiaohongshu/app-v2/product-review-overview.md) | 0.01 / call | sync | Returns product review statistics and feedback details for a specific item on Xiaohongshu (RED), filtered by SKU… |
| [`xiaohongshu/app-v2/product-reviews`](../models/xiaohongshu/app-v2/product-reviews.md) | 0.01 / call | sync | Returns customer reviews for a specified Xiaohongshu e-commerce SKU. Supports pagination, sorting strategy selection,… |
| [`xiaohongshu/app-v2/search-groups`](../models/xiaohongshu/app-v2/search-groups.md) | 0.01 / call | sync | Searches Xiaohongshu community groups by keyword with support for pagination, recommendation flags, and search filters. |
| [`xiaohongshu/app-v2/search-images`](../models/xiaohongshu/app-v2/search-images.md) | 0.01 / call | sync | Returns image notes and matching post metadata for a specified search keyword. Results include image URLs, engagement… |
| [`xiaohongshu/app-v2/search-notes`](../models/xiaohongshu/app-v2/search-notes.md) | 0.01 / call | sync | Search Xiaohongshu (RED / Little Red Book) notes by keyword and get titles, authors, cover images and like, collect,… |
| [`xiaohongshu/app-v2/search-products`](../models/xiaohongshu/app-v2/search-products.md) | 0.01 / call | sync | Returns Xiaohongshu product search results based on a target keyword. Includes product card details, goods… |
| [`xiaohongshu/app-v2/search-users`](../models/xiaohongshu/app-v2/search-users.md) | 0.01 / call | sync | Returns Xiaohongshu user profiles matching a specified query term. Includes user identifiers, verification details,… |
| [`xiaohongshu/app-v2/topic-feed`](../models/xiaohongshu/app-v2/topic-feed.md) | 0.01 / call | sync | Returns a list of notes listed under a specified topic page on Xiaohongshu (RED). Supports sorting options and cursor… |
| [`xiaohongshu/app-v2/topic-info`](../models/xiaohongshu/app-v2/topic-info.md) | 0.01 / call | sync | Returns topic page details such as topic name, view count, discussion count, and share info by topic page ID. Supports… |
| [`xiaohongshu/app-v2/user-faved-notes`](../models/xiaohongshu/app-v2/user-faved-notes.md) | 0.01 / call | sync | Returns a paginated list of notes favorited by a specified Xiaohongshu (RED) user. Supports querying by user ID or… |
| [`xiaohongshu/app-v2/user-info`](../models/xiaohongshu/app-v2/user-info.md) | 0.01 / call | sync | Returns detailed profile data for a Xiaohongshu user. Look up accounts by providing either a specific user identifier… |
| [`xiaohongshu/app-v2/user-posted-notes`](../models/xiaohongshu/app-v2/user-posted-notes.md) | 0.01 / call | sync | Retrieves a list of notes posted by a specific Xiaohongshu user with cursor pagination. Query by providing a user… |
| [`xiaohongshu/app-v2/video-note-detail`](../models/xiaohongshu/app-v2/video-note-detail.md) | 0.01 / call | sync | Returns detailed metadata for a video note on Xiaohongshu (RED) using an identifier or a share link. |
| [`xiaohongshu/creator-hot-inspiration-feed`](../models/xiaohongshu/creator-hot-inspiration-feed.md) | 0.021429 / call | sync | Get the Xiaohongshu (RedNote) creator center hot inspiration feed with cursor pagination. Use it to discover… |
| [`xiaohongshu/ec/product-detail`](../models/xiaohongshu/ec/product-detail.md) | 0.028571 / call | sync | Get a Xiaohongshu (RedNote) shop product by SKU ID, with title, price, images, specifications, seller and sales… |
| [`xiaohongshu/ec/search-products`](../models/xiaohongshu/ec/search-products.md) | 0.028571 / call | sync | Search products sold in Xiaohongshu (RedNote) shops by keyword, with price, sales and shop info. |
| [`xiaohongshu/followers-list`](../models/xiaohongshu/followers-list.md) | example: 0.008334 | sync | List followers of a specified Xiaohongshu account using a user ID or profile URL. Returns follower profile… |
| [`xiaohongshu/following-list`](../models/xiaohongshu/following-list.md) | example: 0.008334 | sync | List the accounts followed by a specific Xiaohongshu user using their profile ID or profile URL. |
| [`xiaohongshu/hot-search`](../models/xiaohongshu/hot-search.md) | 0.021429 / call | sync | Search Xiaohongshu (RedNote) hot-content entries with optional keyword, content-category path, pagination, ranking… |
| [`xiaohongshu/note-comment`](../models/xiaohongshu/note-comment.md) | 0.021429 / call | sync | Get comments for a Xiaohongshu (RedNote) note with cursor pagination and normal, latest, or like-count sorting. Use it… |
| [`xiaohongshu/note-detail`](../models/xiaohongshu/note-detail.md) | 0.021429 / call | sync | Get Xiaohongshu (RedNote) details for a note identified by a note ID or supported explore URL. Use it to perform… |
| [`xiaohongshu/note-location`](../models/xiaohongshu/note-location.md) | example: 0.008334 | sync | Look up the geographical location details tagged on a specific Xiaohongshu note using its URL. |
| [`xiaohongshu/pgy-v2/blogger-user-id`](../models/xiaohongshu/pgy-v2/blogger-user-id.md) | 0.021429 / call | sync | Get a Xiaohongshu Pugongying creator profile and cooperation quote information for a known user ID. Use it to review a… |
| [`xiaohongshu/pgy-v2/blogger-v2`](../models/xiaohongshu/pgy-v2/blogger-v2.md) | 0.071429 / call | sync | Search Xiaohongshu Pugongying creators with campaign filters and sorting by followers, daily-note median reads or… |
| [`xiaohongshu/pgy-v2/content-square-search-note-v2`](../models/xiaohongshu/pgy-v2/content-square-search-note-v2.md) | 0.021429 / call | sync | Search Xiaohongshu Pugongying Content Square notes by keyword or browse all notes, with business-category, ranking,… |
| [`xiaohongshu/pgy-v2/data-core-data`](../models/xiaohongshu/pgy-v2/data-core-data.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying core data for a creator with business, note-type, date-range, and advertisement filters.… |
| [`xiaohongshu/pgy-v2/data-v2-cost-effective`](../models/xiaohongshu/pgy-v2/data-v2-cost-effective.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying cost-effectiveness analysis for a known creator. Use it to assess cooperation… |
| [`xiaohongshu/pgy-v2/data-v2-kol-content-tags`](../models/xiaohongshu/pgy-v2/data-v2-kol-content-tags.md) | 0.021429 / call | sync | Content category tags of a Xiaohongshu (RedNote) Pugongying creator by user ID, showing which subjects the creator… |
| [`xiaohongshu/pgy-v2/data-v2-notes-detail`](../models/xiaohongshu/pgy-v2/data-v2-notes-detail.md) | 0.021429 / call | sync | Get a paginated Xiaohongshu Pugongying creator note list with advertisement, sort-order, note-type, and third-platform… |
| [`xiaohongshu/pgy-v2/data-v3-data-summary`](../models/xiaohongshu/pgy-v2/data-v3-data-summary.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying data summary for a creator's daily or cooperation notes. Use it to compare aggregate… |
| [`xiaohongshu/pgy-v2/data-v3-fans-summary`](../models/xiaohongshu/pgy-v2/data-v3-fans-summary.md) | 0.021429 / call | sync | Get the Xiaohongshu Pugongying follower summary for a known creator. Use it to review the account's aggregate audience… |
| [`xiaohongshu/pgy-v2/data-v3-notes-rate`](../models/xiaohongshu/pgy-v2/data-v3-notes-rate.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying aggregate note performance metrics for a creator with business, note-type, date-range, and… |
| [`xiaohongshu/pgy-v2/kol-similar-kol`](../models/xiaohongshu/pgy-v2/kol-similar-kol.md) | 0.021429 / call | sync | Get paginated Xiaohongshu Pugongying creators similar to a known creator. Use it to expand a campaign shortlist from… |
| [`xiaohongshu/pgy-v2/note-id-detail`](../models/xiaohongshu/pgy-v2/note-id-detail.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying details for a known note ID. Use it to review an individual note during creator or campaign… |
| [`xiaohongshu/pgy-v2/user-id-fans-overall-new-history`](../models/xiaohongshu/pgy-v2/user-id-fans-overall-new-history.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying follower history for a creator over the selected 30- or 90-day period. Use it to track… |
| [`xiaohongshu/pgy-v2/user-id-fans-profile`](../models/xiaohongshu/pgy-v2/user-id-fans-profile.md) | 0.021429 / call | sync | Get Xiaohongshu Pugongying follower profile data for a known creator. Use it to review a creator's audience profile… |
| [`xiaohongshu/pgy/blogger-core-data`](../models/xiaohongshu/pgy/blogger-core-data.md) | 0.02 / call | sync | Returns Pugongying core performance metrics and daily trend data for a specified Xiaohongshu blogger, filterable by… |
| [`xiaohongshu/pgy/blogger-data-summary`](../models/xiaohongshu/pgy/blogger-data-summary.md) | 0.02 / call | sync | Returns an account-level data summary for a Xiaohongshu blogger on the Pugongying (PGY) platform based on the… |
| [`xiaohongshu/pgy/blogger-detail`](../models/xiaohongshu/pgy/blogger-detail.md) | 0.02 / call | sync | Retrieves detailed profile information for a specific Xiaohongshu blogger on the PGY platform using their user ID.… |
| [`xiaohongshu/pgy/blogger-fans-history`](../models/xiaohongshu/pgy/blogger-fans-history.md) | 0.02 / call | sync | Returns historical follower growth counts for a Xiaohongshu Pugongying blogger over time based on user ID and a… |
| [`xiaohongshu/pgy/blogger-fans-profile`](../models/xiaohongshu/pgy/blogger-fans-profile.md) | 0.02 / call | sync | Returns demographic distributions for a blogger's follower base, including gender, age, region, interests, and device… |
| [`xiaohongshu/pgy/blogger-fans-summary`](../models/xiaohongshu/pgy/blogger-fans-summary.md) | 0.02 / call | sync | Returns an overview of a Xiaohongshu blogger audience on PGY, including fan scale and activity metrics. Looks up fan… |
| [`xiaohongshu/pgy/blogger-filter-options`](../models/xiaohongshu/pgy/blogger-filter-options.md) | 0.02 / call | sync | Get PGY blogger filter options on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/blogger-list`](../models/xiaohongshu/pgy/blogger-list.md) | 0.02 / call | sync | Returns a paginated list of cooperable Xiaohongshu Pugongying bloggers matched under a specific brand. Filter… |
| [`xiaohongshu/pgy/blogger-notes`](../models/xiaohongshu/pgy/blogger-notes.md) | 0.02 / call | sync | Returns notes posted by a specific blogger on the Xiaohongshu Pugongying platform. Supports filtering by note type,… |
| [`xiaohongshu/pgy/blogger-notes-rate`](../models/xiaohongshu/pgy/blogger-notes-rate.md) | 0.02 / call | sync | Returns overall note performance metrics from a creator's data overview on Pugongying. Supports filtering by date… |
| [`xiaohongshu/pgy/blogger-notes-v2`](../models/xiaohongshu/pgy/blogger-notes-v2.md) | 0.02 / call | sync | Get PGY blogger note cases v2 (cross-platform) on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/blogger-similar`](../models/xiaohongshu/pgy/blogger-similar.md) | 0.02 / call | sync | Get PGY similar bloggers on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/content-square`](../models/xiaohongshu/pgy/content-square.md) | 0.02 / call | sync | PGY content square leaderboards on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/keyword-daily`](../models/xiaohongshu/pgy/keyword-daily.md) | 0.02 / call | sync | PGY keyword daily trend on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/keyword-related`](../models/xiaohongshu/pgy/keyword-related.md) | 0.02 / call | sync | PGY related keywords on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/keyword-stat`](../models/xiaohongshu/pgy/keyword-stat.md) | 0.02 / call | sync | PGY keyword overview on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/live-blogger-list`](../models/xiaohongshu/pgy/live-blogger-list.md) | 0.02 / call | sync | PGY live blogger square on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/note-comments`](../models/xiaohongshu/pgy/note-comments.md) | 0.01 / call | sync | Get PGY note featured comments on Xiaohongshu. Returns the platform data as structured JSON. |
| [`xiaohongshu/pgy/note-detail`](../models/xiaohongshu/pgy/note-detail.md) | 0.02 / call | sync | Returns detailed information for a specific Pugongying (PGY) note on Xiaohongshu (RED). Look up content and metadata… |
| [`xiaohongshu/search-note`](../models/xiaohongshu/search-note.md) | 0.021429 / call | sync | Search Xiaohongshu (RedNote) notes by keyword with page-based pagination, sorting and note-type filters. The V2… |
| [`xiaohongshu/search-recommend`](../models/xiaohongshu/search-recommend.md) | 0.021429 / call | sync | Get Xiaohongshu (RedNote) search keyword suggestions for a submitted seed term. Use it to expand query sets, refine… |
| [`xiaohongshu/search-user`](../models/xiaohongshu/search-user.md) | 0.021429 / call | sync | Search Xiaohongshu (RedNote) users by keyword with page-based pagination. Use it to support creator discovery, account… |
| [`xiaohongshu/transcript`](../models/xiaohongshu/transcript.md) | example: 0.025001 | sync | Get transcripts and structured text analysis from Xiaohongshu video notes using a note link or identifier. |
| [`xiaohongshu/user`](../models/xiaohongshu/user.md) | 0.021429 / call | sync | Get a Xiaohongshu (RedNote) user profile from a user ID or supported profile URL. Use it to support creator discovery,… |
| [`xiaohongshu/user-note-list`](../models/xiaohongshu/user-note-list.md) | 0.021429 / call | sync | Get a user's published public Xiaohongshu (RedNote) notes by user ID or supported profile URL, with lastCursor… |
| [`xiaohongshu/web-v3/homefeed`](../models/xiaohongshu/web-v3/homefeed.md) | 0.01 / call | sync | Retrieves recommended notes from the Xiaohongshu homepage feed. Supports filtering by category channel, restricting… |
| [`xiaohongshu/web-v3/homefeed-categories`](../models/xiaohongshu/web-v3/homefeed-categories.md) | 0.01 / call | sync | Returns a list of available homefeed category channels on Xiaohongshu (RED). Use this endpoint to inspect valid… |
| [`xiaohongshu/web-v3/note-detail`](../models/xiaohongshu/web-v3/note-detail.md) | 0.01 / call | sync | Returns detailed information for a specific Xiaohongshu note using its identifier and security token obtained from a… |
| [`xiaohongshu/web-v3/search-suggest`](../models/xiaohongshu/web-v3/search-suggest.md) | 0.01 / call | sync | Returns search query suggestions and autocomplete terms from Xiaohongshu (RED). Accepts an optional search query… |
| [`xiaohongshu/web-v3/user-info`](../models/xiaohongshu/web-v3/user-info.md) | 0.01 / call | sync | Returns public profile details and interaction metrics for a specific Xiaohongshu account based on the provided user ID. |
| [`xigua/app-v2/one-video`](../models/xigua/app-v2/one-video.md) | 0.001 / call | sync | Returns lightweight single video data and associated related video information from Xigua for a specific post by its… |
| [`xigua/app-v2/one-video-play-url`](../models/xigua/app-v2/one-video-play-url.md) | 0.001 / call | sync | Returns the direct playback URL for a specific Xigua video using its unique item identifier. Developers supply the… |
| [`xigua/app-v2/search-video`](../models/xigua/app-v2/search-video.md) | 0.001 / call (free quota) | sync | Search Xigua Video (ByteDance long-form video) by keyword: titles, creators, duration, publish time and comment… |
| [`xigua/app-v2/user-info`](../models/xigua/app-v2/user-info.md) | 0.001 / call | sync | Returns profile and personal information for a specified Xigua account. Queries details using the target user… |
| [`xigua/app-v2/user-post-list`](../models/xigua/app-v2/user-post-list.md) | 0.001 / call | sync | Returns a list of posts from a specific Xigua user account. Supports paginated results using timestamp cursor tokens. |
| [`xigua/app-v2/video-comment-list`](../models/xigua/app-v2/video-comment-list.md) | 0.001 / call | sync | Returns comments for a specified Xigua video. Supports paginating through discussion threads using offset and result… |
| [`ximalaya/album-comments`](../models/ximalaya/album-comments.md) | 0.03 / call | sync | Retrieve comments for an album with pagination. Returns comment content, author nickname, likes, reply count, region,… |
| [`ximalaya/album-info`](../models/ximalaya/album-info.md) | 0.03 / call | sync | Retrieve detailed metadata for a single album by its numeric ID. Returns title, cover, play count, subscription count,… |
| [`ximalaya/album-tracks`](../models/ximalaya/album-tracks.md) | 0.03 / call | sync | List tracks within an album with pagination. Returns track title, duration (seconds), play count, likes, comments… |
| [`ximalaya/categories`](../models/ximalaya/categories.md) | 0.03 / call | sync | Retrieve all top-level content categories on Ximalaya. Each category has a pinyin name usable as a key in… |
| [`ximalaya/category-albums`](../models/ximalaya/category-albums.md) | 0.03 / call | sync | List albums within a category, sorted by popularity. Category is identified by its pinyin name (from get_categories).… |
| [`ximalaya/search-albums`](../models/ximalaya/search-albums.md) | 0.03 / call | sync | Full-text search for albums by keyword. Supports Chinese and English queries. Returns paginated results with album… |
| [`ximalaya/user-info`](../models/ximalaya/user-info.md) | 0.03 / call | sync | Retrieve public profile information for a user or anchor by numeric UID. Returns nickname, avatar, fan count,… |
| [`xing/company`](../models/xing/company.md) | example: 0.002084 | sync | Look up company profile information on XING using a company slug or URL. Returns organization metadata such as… |
| [`xing/company-directory`](../models/xing/company-directory.md) | example: 0.017084 | sync | List curated company directory entries or industries from XING based on the chosen section. |
| [`xing/company-posts`](../models/xing/company-posts.md) | example: 0.045 | sync | List recent feed posts from a designated organization's XING profile page. Takes a company slug or page URL and… |
| [`xing/job-detail`](../models/xing/job-detail.md) | example: 0.002084 | sync | Retrieves comprehensive information about a specific XING job posting using its URL. |
| [`xing/jobs`](../models/xing/jobs.md) | examples: 0.002084–0.01042 | sync | Search job openings on XING by keywords, location, employment type, discipline, and salary thresholds. Returns… |
| [`xing/profile`](../models/xing/profile.md) | example: 0.002084 | sync | Retrieve profile information or job posting details from XING using a target page link. |
| [`yahoo-auctions-jp/category-facets`](../models/yahoo-auctions-jp/category-facets.md) | ~0.01 | sync | To discover category ids to pass to search, or to see brand and price distribution for a category or keyword. |
| [`yahoo-auctions-jp/compare-market-price`](../models/yahoo-auctions-jp/compare-market-price.md) | 0.03 / call | sync | Compound endpoint that identifies active listings priced significantly below the 180-day market average (less than 80%… |
| [`yahoo-auctions-jp/completed-listing-evidence`](../models/yahoo-auctions-jp/completed-listing-evidence.md) | 0.03 / call | sync | Read the public Yahoo Auctions item page for one listing and return the price, timing and status facts exactly as the… |
| [`yahoo-auctions-jp/item`](../models/yahoo-auctions-jp/item.md) | ~0.01 | sync | Full detail for an auction id from search or a pasted auctions.yahoo.co.jp / page.auctions.yahoo.co.jp listing URL. |
| [`yahoo-auctions-jp/search`](../models/yahoo-auctions-jp/search.md) | ~0.01 | sync | Start here to find auction ids (then call item) or to get sold-price history for a keyword. |
| [`yahoo-auctions-jp/search-completed-listings`](../models/yahoo-auctions-jp/search-completed-listings.md) | 0.03 / call | sync | Search completed/sold listings to get historical market price data. Returns items with final sold prices and 180-day… |
| [`yahoo-auctions-jp/search-listings`](../models/yahoo-auctions-jp/search-listings.md) | 0.03 / call | sync | Search active auction and fixed-price listings by keyword and category. |
| [`yahoo-auctions-jp/seller`](../models/yahoo-auctions-jp/seller.md) | ~0.01 | sync | After search or item returned a seller user_id and you need the seller's rating or profile. |
| [`yahoo-auctions-jp/suggest`](../models/yahoo-auctions-jp/suggest.md) | ~0.01 | sync | Before search when the exact Japanese term is unknown; an unknown prefix legitimately returns no keywords. |
| [`yahoo-finance/analyst`](../models/yahoo-finance/analyst.md) | example: 0.002084 | sync | Get consensus analyst recommendations and recent rating changes for a specific stock ticker symbol. |
| [`yahoo-finance/closing-price`](../models/yahoo-finance/closing-price.md) | ~0.00099 | sync | Get a stock or ETF's latest price and previous closing price from Yahoo Finance by ticker symbol, with day high/low,… |
| [`yahoo-finance/company-profile`](../models/yahoo-finance/company-profile.md) | 0.05 / call | async | Obtain a detailed company profile including business summary, key executives, sector, industry, and financial metrics… |
| [`yahoo-finance/earnings`](../models/yahoo-finance/earnings.md) | example: 0.012 | sync | Get upcoming earnings announcement dates, analyst coverage counts, and historical quarterly EPS data for a US-listed… |
| [`yahoo-finance/financials`](../models/yahoo-finance/financials.md) | example: 0.002084 | sync | Retrieve comprehensive balance sheet and cash flow statements for a specified ticker symbol. The endpoint returns… |
| [`yahoo-finance/historical-data`](../models/yahoo-finance/historical-data.md) | 0.05 / call | async | Extract historical OHLCV price data for a single ticker over a configurable date range and interval. Returns… |
| [`yahoo-finance/institutional-holdings`](../models/yahoo-finance/institutional-holdings.md) | example: 0.012 | sync | Get institutional ownership metrics, position changes, and top institutional holders for a US-listed stock ticker. |
| [`yahoo-finance/options`](../models/yahoo-finance/options.md) | example: 0.002084 | sync | Fetch options chain data, including call and put contracts, strike prices, and expiration dates, for a specified stock… |
| [`yahoo-finance/quote`](../models/yahoo-finance/quote.md) | ~0.00099 | sync | Look up a stock or ETF by ticker symbol and get its Yahoo Finance quote (price, market cap, volume, and key stats) as… |
| [`yahoo-finance/search-tickers`](../models/yahoo-finance/search-tickers.md) | 0.05 / call | async | Search for stock tickers and companies by name or keyword. Returns matching equities, ETFs, and other instruments… |
| [`yahoo-finance/statistics`](../models/yahoo-finance/statistics.md) | example: 0.012 | sync | Look up key financial statistics, valuation metrics, and share information for a single US-listed stock ticker. |
| [`yahoo-finance/stock-news`](../models/yahoo-finance/stock-news.md) | 0.05 / call | async | Gather the latest financial news articles related to a specified stock ticker. Returns headlines, publishers, links,… |
| [`yahoo-finance/trending`](../models/yahoo-finance/trending.md) | examples: 0.002084–0.04168 | sync | List trending financial assets from Yahoo Finance using curated screener categories like top gainers, most active… |
| [`yahoo/images`](../models/yahoo/images.md) | 0.015 / call | sync | Yahoo Images results for a keyword: image URLs, thumbnails, sizes and source pages. |
| [`yahoo/search`](../models/yahoo/search.md) | 0.01 / call | sync | Get Yahoo web results for a query with organic results, related searches and pagination, localized by domain and… |

Page 28 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-27.md) · [Next page](api-29.md)
