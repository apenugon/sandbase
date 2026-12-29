# SandBase data APIs · `pipixia/app/short-url` to `reddit/search`

Page 20 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-19.md) · [Next page](api-21.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`pipixia/app/short-url`](../models/pipixia/app/short-url.md) | 0.001 / call | sync | Returns a shortened link for a specified web address. Takes an original web link as input and converts it into a… |
| [`pipixia/app/user-follower-list`](../models/pipixia/app/user-follower-list.md) | 0.001 / call | sync | Returns a list of followers for a specified Pipixia user account. Supports pagination through cursor tokens to… |
| [`pipixia/app/user-following-list`](../models/pipixia/app/user-following-list.md) | 0.001 / call | sync | Retrieves the list of accounts followed by a specified Pipixia user. Returns profile summaries and engagement… |
| [`pipixia/app/user-info`](../models/pipixia/app/user-info.md) | 0.001 / call | sync | Retrieves public profile details for a Pipixia user, including avatar image URLs. Takes a user identifier obtained… |
| [`pipixia/app/user-post-list`](../models/pipixia/app/user-post-list.md) | 0.001 / call | sync | Returns a list of posts, including videos and photos, for a specified user profile. Supports pagination via cursor and… |
| [`polymarket/activity`](../models/polymarket/activity.md) | 0.012 / call | sync | A wallet's activity feed: trades, splits, merges, redemptions, rewards and conversions, with time-range and type… |
| [`polymarket/book`](../models/polymarket/book.md) | 0.012 / call | sync | Retrieves the order book summary for a specific token ID. Includes bids, asks, market details, and last trade price. |
| [`polymarket/builders-leaderboard`](../models/polymarket/builders-leaderboard.md) | 0.012 / call | sync | Leaderboard of Polymarket builders (apps routing orders) by volume for a time period. |
| [`polymarket/builders-volume`](../models/polymarket/builders-volume.md) | 0.012 / call | sync | Daily, weekly or monthly volume of Polymarket builders over time. |
| [`polymarket/clob-markets`](../models/polymarket/clob-markets.md) | 0.012 / call | sync | Returns all CLOB-level parameters for a market in a single call — tokens, tick size, base fees, rewards, RFQ status,… |
| [`polymarket/closed-positions`](../models/polymarket/closed-positions.md) | 0.012 / call | sync | A wallet's closed positions with realized PnL, newest first, from the Data API v2. |
| [`polymarket/comments`](../models/polymarket/comments.md) | 0.00044 / call (free quota) | sync | List comments from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/comments-by-id`](../models/polymarket/comments-by-id.md) | 0.00044 / call (free quota) | sync | Get comments by comment id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/comments-user-address`](../models/polymarket/comments-user-address.md) | 0.00044 / call (free quota) | sync | Get comments by user address from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/events`](../models/polymarket/events.md) | 0.00044 / call (free quota) | sync | List events with offset based pagination and filter parameters. |
| [`polymarket/events-by-id`](../models/polymarket/events-by-id.md) | 0.00044 / call (free quota) | sync | Get event by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/events-keyset`](../models/polymarket/events-keyset.md) | 0.00044 / call (free quota) | sync | List events with cursor based keyset pagination. Use next_cursor as after_cursor to fetch the next page. The offset… |
| [`polymarket/events-slug`](../models/polymarket/events-slug.md) | 0.00044 / call (free quota) | sync | Get event by slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/events-tags`](../models/polymarket/events-tags.md) | 0.00044 / call (free quota) | sync | Get event tags from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/fee-rate`](../models/polymarket/fee-rate.md) | 0.012 / call | sync | Retrieves the base fee rate for a specific token ID. The fee rate can be provided either as a query parameter or as a… |
| [`polymarket/fee-rate-by-token-id`](../models/polymarket/fee-rate-by-token-id.md) | 0.012 / call | sync | Retrieves the base fee rate for a specific token ID using the token ID as a path parameter. |
| [`polymarket/holders`](../models/polymarket/holders.md) | 0.00044 / call (free quota) | sync | Top holders of each outcome token in a market by condition ID, with balances and optional PnL. |
| [`polymarket/last-trade-price`](../models/polymarket/last-trade-price.md) | 0.012 / call | sync | Retrieves the last trade price and side for a specific token ID. Returns default values of 0.5 for price and empty… |
| [`polymarket/leaderboard`](../models/polymarket/leaderboard.md) | 0.012 / call | sync | Polymarket trader leaderboard by PnL or volume, for a time period and category. |
| [`polymarket/live-volume`](../models/polymarket/live-volume.md) | 0.00044 / call (free quota) | sync | Live taker volume for an event by event ID, in total and per market. |
| [`polymarket/market-positions`](../models/polymarket/market-positions.md) | 0.012 / call | sync | Positions held in one market by condition ID, with each holder wallet, size, value and PnL. |
| [`polymarket/markets`](../models/polymarket/markets.md) | 0.00044 / call (free quota) | sync | List markets from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-by-id`](../models/polymarket/markets-by-id.md) | 0.00044 / call (free quota) | sync | Get market by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-by-token`](../models/polymarket/markets-by-token.md) | 0.00044 / call | sync | Get market by token from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-keyset`](../models/polymarket/markets-keyset.md) | 0.00044 / call (free quota) | sync | List markets (keyset pagination) from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-slug`](../models/polymarket/markets-slug.md) | 0.00044 / call | sync | Get market by slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/markets-tags`](../models/polymarket/markets-tags.md) | 0.00044 / call (free quota) | sync | Get market tags by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/midpoint`](../models/polymarket/midpoint.md) | 0.012 / call | sync | Retrieves the midpoint price for a specific token ID. The midpoint is calculated as the average of the best bid and… |
| [`polymarket/oi`](../models/polymarket/oi.md) | 0.00044 / call (free quota) | sync | Open interest in USDC for one or more markets by condition ID. |
| [`polymarket/positions`](../models/polymarket/positions.md) | 0.012 / call | sync | A wallet's positions across their lifecycle (open, redeemable, mergeable, closed), with size, average price, current… |
| [`polymarket/price`](../models/polymarket/price.md) | 0.012 / call | sync | Retrieves the best market price for a specific token ID and side (bid or ask). Returns the best bid price for BUY side… |
| [`polymarket/prices-history`](../models/polymarket/prices-history.md) | 0.012 / call | sync | Get prices history from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/public-profile`](../models/polymarket/public-profile.md) | 0.00044 / call (free quota) | sync | Get public profile by wallet address from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/public-search`](../models/polymarket/public-search.md) | 0.012 / call | sync | Search markets, events, and profiles from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/rewards-markets`](../models/polymarket/rewards-markets.md) | 0.012 / call | sync | Get raw rewards for a specific market from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/rewards-markets-current`](../models/polymarket/rewards-markets-current.md) | 0.012 / call | sync | Returns the current active rewards configurations for markets. |
| [`polymarket/rewards-markets-multi`](../models/polymarket/rewards-markets-multi.md) | 0.012 / call | sync | Returns multiple markets with rewards and supports filtering and sorting. |
| [`polymarket/sampling-markets`](../models/polymarket/sampling-markets.md) | 0.012 / call | sync | Returns sampling markets with richer descriptive metadata, token summaries, and tags. |
| [`polymarket/sampling-simplified-markets`](../models/polymarket/sampling-simplified-markets.md) | 0.012 / call | sync | Returns sampling simplified markets with reward and token summaries. |
| [`polymarket/series`](../models/polymarket/series.md) | 0.00044 / call (free quota) | sync | List series from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/series-by-id`](../models/polymarket/series-by-id.md) | 0.00044 / call (free quota) | sync | Get series by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/simplified-markets`](../models/polymarket/simplified-markets.md) | 0.012 / call | sync | Returns simplified CLOB markets with token and reward summaries. |
| [`polymarket/sports`](../models/polymarket/sports.md) | 0.00044 / call (free quota) | sync | Get sports metadata information from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/sports-market-types`](../models/polymarket/sports-market-types.md) | 0.00044 / call (free quota) | sync | Get valid sports market types from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/spread`](../models/polymarket/spread.md) | 0.012 / call | sync | Retrieves the spread for a specific token ID. The spread is the difference between the best ask and best bid prices. |
| [`polymarket/supported-assets`](../models/polymarket/supported-assets.md) | 0.012 / call | sync | Get supported assets for deposits and withdrawals on the bridge. |
| [`polymarket/tags`](../models/polymarket/tags.md) | 0.00044 / call (free quota) | sync | List tags from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-by-id`](../models/polymarket/tags-by-id.md) | 0.00044 / call | sync | Get tag by id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-related-tags`](../models/polymarket/tags-related-tags.md) | 0.00044 / call | sync | Get related tags (relationships) by tag id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-related-tags-tags`](../models/polymarket/tags-related-tags-tags.md) | 0.00044 / call | sync | Get tags related to a tag id from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug`](../models/polymarket/tags-slug.md) | 0.00044 / call | sync | Get tag by slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug-related-tags`](../models/polymarket/tags-slug-related-tags.md) | 0.00044 / call | sync | Get related tags (relationships) by tag slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tags-slug-related-tags-tags`](../models/polymarket/tags-slug-related-tags-tags.md) | 0.00044 / call | sync | Get tags related to a tag slug from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/teams`](../models/polymarket/teams.md) | 0.00044 / call | sync | List teams from Polymarket. Returns the official Polymarket API response unchanged. |
| [`polymarket/tick-size`](../models/polymarket/tick-size.md) | 0.012 / call | sync | Retrieves the minimum tick size (price increment) for a specific token ID. The tick size can be provided either as a… |
| [`polymarket/tick-size-by-token-id`](../models/polymarket/tick-size-by-token-id.md) | 0.012 / call | sync | Retrieves the minimum tick size (price increment) for a specific token ID using the token ID as a path parameter. |
| [`polymarket/time`](../models/polymarket/time.md) | 0.012 / call | sync | Returns the current Unix timestamp of the server. This can be used to synchronize client time with server time. |
| [`polymarket/traded`](../models/polymarket/traded.md) | 0.012 / call | sync | A wallet's profile stats: total trades, biggest win, profile views and join date. |
| [`polymarket/value`](../models/polymarket/value.md) | 0.012 / call | sync | Current USD value of a wallet's open positions, optionally limited to given markets. |
| [`product-hunt/category-posts`](../models/product-hunt/category-posts.md) | example: 0.045 | sync | List recent product launches for a specific Product Hunt category. Requires a valid category slug and accepts an… |
| [`product-hunt/comments`](../models/product-hunt/comments.md) | examples: 0.002084–0.006252 | sync | List discussion comments and threads from a Product Hunt post or product page. Supply a target Product Hunt URL and… |
| [`product-hunt/leaderboard`](../models/product-hunt/leaderboard.md) | example: 0.037188 | sync | Get the top 50 Product Hunt launches for a specific week, month, or year. Accepts an optional date string and period… |
| [`product-hunt/post-detail`](../models/product-hunt/post-detail.md) | example: 0.001 | sync | Get the current vote count, status, and metadata for an individual Product Hunt launch using its numeric post ID. |
| [`product-hunt/profile`](../models/product-hunt/profile.md) | example: 0.004167 | sync | Get profile metadata, launch details, and community ratings for a Product Hunt listing using its page URL. |
| [`product-hunt/reviews`](../models/product-hunt/reviews.md) | examples: 0.002084–0.006252 | sync | Retrieve star ratings, user feedback, pros, and cons for products on Product Hunt using a product URL. |
| [`product-hunt/trending`](../models/product-hunt/trending.md) | examples: 0.002084–0.004168 | sync | List trending products from Product Hunt over a selectable lookback window up to 30 days. Results include product… |
| [`product-recalls/eu-recall-detail`](../models/product-recalls/eu-recall-detail.md) | example: 0.001917 | sync | Get details for an individual EU Safety Gate product recall using its alert number. It returns product identifiers,… |
| [`product-recalls/eu-recall-stats`](../models/product-recalls/eu-recall-stats.md) | example: 0.0045 | sync | List aggregate counts of European Union Safety Gate product safety alerts grouped by category, origin, country, or… |
| [`product-recalls/eu-recalls`](../models/product-recalls/eu-recalls.md) | example: 0.004188 | sync | List safety alerts for non-food consumer products from the European Safety Gate system. Filter records by product… |
| [`product-recalls/identifier-search`](../models/product-recalls/identifier-search.md) | example: 0.002396 | sync | Look up US, UK, and EU product safety recalls using an Amazon ASIN, UPC, EAN barcode, SKU, or model number. |
| [`product-recalls/recall-totals`](../models/product-recalls/recall-totals.md) | example: 0.0045 | sync | Get total notice counts, recent recall numbers, and latest record dates across US, UK, and EU safety databases without… |
| [`product-recalls/search`](../models/product-recalls/search.md) | example: 0.004188 | sync | Search consumer product safety recalls across the United States, United Kingdom, and European Union using keywords or… |
| [`product-recalls/uk-recall-detail`](../models/product-recalls/uk-recall-detail.md) | example: 0.001917 | sync | Look up detailed safety recall records for a specific UK product notice using its official report link. |
| [`product-recalls/uk-recalls`](../models/product-recalls/uk-recalls.md) | example: 0.004188 | sync | List UK product recalls, safety reports, and safety alerts from the Office for Product Safety and Standards with… |
| [`product-recalls/us-recall-detail`](../models/product-recalls/us-recall-detail.md) | example: 0.001 | sync | Get detailed information about a United States Consumer Product Safety Commission recall using a recall number or… |
| [`product-recalls/us-recalls`](../models/product-recalls/us-recalls.md) | example: 0.001 | sync | List US consumer product safety recalls with details on hazards, affected units, and remedies. Filter notices by… |
| [`ptt/board-categories`](../models/ptt/board-categories.md) | example: 0.0045 | sync | List one level of PTT's board directory hierarchy, starting at the root level or inside a specified folder. Input an… |
| [`ptt/board-posts`](../models/ptt/board-posts.md) | example: 0.019188 | sync | List posts from a specified PTT board in reverse chronological order. It takes a board name or link and returns post… |
| [`ptt/comments`](../models/ptt/comments.md) | example: 0.001 | sync | List comments on a specific PTT post in floor order. Filter entries by sentiment category or specific author username. |
| [`ptt/hot-boards`](../models/ptt/hot-boards.md) | example: 0.0045 | sync | List PTT boards with the highest current user activity, sorted by active online count. Filter results by category or… |
| [`ptt/post-detail`](../models/ptt/post-detail.md) | example: 0.001 | sync | Get the full text, interaction scores, and complete comment thread for a specific PTT post using its URL. |
| [`ptt/search`](../models/ptt/search.md) | example: 0.019188 | sync | Search for posts within a specified PTT board using title keywords or platform operators. |
| [`pubmed/article`](../models/pubmed/article.md) | ~0.01 | sync | After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one… |
| [`pubmed/full-text`](../models/pubmed/full-text.md) | ~0.01 | sync | Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article`… |
| [`pubmed/related`](../models/pubmed/related.md) | ~0.01 | sync | Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it… |
| [`pubmed/resolve-ids`](../models/pubmed/resolve-ids.md) | ~0.01 | sync | Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`. |
| [`pubmed/search`](../models/pubmed/search.md) | ~0.01 | sync | Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the… |
| [`pubmed/summaries`](../models/pubmed/summaries.md) | ~0.01 | sync | Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved… |
| [`pypi/changelog`](../models/pypi/changelog.md) | ~0.01 | sync | Incrementally track everything that changes on PyPI: poll with the last seen serial. |
| [`pypi/files`](../models/pypi/files.md) | ~0.01 | sync | Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the… |
| [`pypi/project`](../models/pypi/project.md) | ~0.01 | sync | Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and… |
| [`pypi/provenance`](../models/pypi/provenance.md) | ~0.01 | sync | Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting… |
| [`pypi/recent-releases`](../models/pypi/recent-releases.md) | ~0.01 | sync | Watch for new versions of a package, or discover what was just released or created on PyPI. |
| [`pypi/release`](../models/pypi/release.md) | ~0.01 | sync | Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was… |
| [`pypi/stats`](../models/pypi/stats.md) | ~0.01 | sync | Size PyPI as a whole or see which projects dominate its storage. |
| [`pypi/user-projects`](../models/pypi/user-projects.md) | ~0.01 | sync | Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links). |
| [`querit/search`](../models/querit/search.md) | ~0.0048 | sync | Search the web with Querit and get ranked results with title, URL, snippet and optional page content chunks for AI… |
| [`quora/answers`](../models/quora/answers.md) | examples: 0.002084–0.02084 | sync | Search Quora answers matching specific keywords. Returns answer text, author profiles, question links, and engagement… |
| [`quora/posts`](../models/quora/posts.md) | examples: 0.002084–0.02084 | sync | Search Quora posts by keyword and retrieve matching posts with engagement metrics, author metadata, and content… |
| [`quora/profiles`](../models/quora/profiles.md) | examples: 0.002084–0.02084 | sync | Search Quora user profiles by keyword to retrieve account details, credentials, and follower counts. |
| [`quora/questions`](../models/quora/questions.md) | examples: 0.002084–0.02084 | sync | Search for Quora questions matching specific keywords and retrieve engagement metrics like answer counts and follower… |
| [`quora/search`](../models/quora/search.md) | examples: 0.002084–0.02084 | sync | Search Quora for questions, answers, posts, profiles, and spaces matching a target keyword. Retrieve engagement… |
| [`quora/topics`](../models/quora/topics.md) | examples: 0.002084–0.02084 | sync | Search for Quora topics by keyword to retrieve topic names, identifiers, URLs, and follower counts. |
| [`realtor/property`](../models/realtor/property.md) | 0.00015 / call | async | Get a Realtor.com property by listing URL with price, history, beds, baths, size, lot, year built, schools, agent and… |
| [`realtor/search`](../models/realtor/search.md) | 0.00015 / call | async | Get Realtor.com listings from a search results URL with address, price, beds, baths, size, status and listing link. |
| [`recherche-entreprises/get-company`](../models/recherche-entreprises/get-company.md) | ~0.01 | sync | Due diligence or M&A screening on one French company: SIREN, headcount band, revenue and executives in one call. |
| [`recherche-entreprises/search-companies`](../models/recherche-entreprises/search-companies.md) | ~0.01 | sync | Screening and prospect lists of French companies: e.g. |
| [`recherche-entreprises/search-near-point`](../models/recherche-entreprises/search-near-point.md) | ~0.01 | sync | Local market mapping: which companies operate establishments around an address or coordinates, e.g. |
| [`reclame-aqui/company`](../models/reclame-aqui/company.md) | ~0.01 | sync | Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL). |
| [`reclame-aqui/company-complaints`](../models/reclame-aqui/company-complaints.md) | ~0.01 | sync | List or paginate a company's complaints. |
| [`reclame-aqui/complaint`](../models/reclame-aqui/complaint.md) | ~0.01 | sync | Read one complaint's text, the company reply and the consumer's evaluation. |
| [`reclame-aqui/search-companies`](../models/reclame-aqui/search-companies.md) | ~0.01 | sync | Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company,… |
| [`reclame-aqui/search-complaints`](../models/reclame-aqui/search-complaints.md) | ~0.01 | sync | Find complaints about a topic ('reembolso', a product name) across Reclame Aqui or within one company. |
| [`reclame-aqui/segment-ranking`](../models/reclame-aqui/segment-ranking.md) | ~0.01 | sync | Rank companies in a category, e.g. |
| [`reclame-aqui/segments`](../models/reclame-aqui/segments.md) | ~0.01 | sync | Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy. |
| [`reddit/app/check-subreddit-muted`](../models/reddit/app/check-subreddit-muted.md) | 0.001 / call | sync | Checks whether a specified Reddit subreddit is muted by the current account using its ID. Supports an optional flag to… |
| [`reddit/app/comment-replies`](../models/reddit/app/comment-replies.md) | 0.001 / call | sync | Returns replies and nested sub-comments under a Reddit post comment using a continuation cursor. Supports custom… |
| [`reddit/app/community-highlights`](../models/reddit/app/community-highlights.md) | 0.001 / call | sync | Returns featured highlight content for a designated Reddit community, such as popular posts and announcements, by… |
| [`reddit/app/dynamic-search`](../models/reddit/app/dynamic-search.md) | 0.001 / call (free quota) | sync | Search Reddit posts, communities, comments, media and users with the Reddit app search. Sort by relevance, hot, top,… |
| [`reddit/app/games-feed`](../models/reddit/app/games-feed.md) | 0.001 / call | sync | Returns recommended gaming posts from Reddit app feeds. Supports filtering by sorting method and time range, with… |
| [`reddit/app/home-feed`](../models/reddit/app/home-feed.md) | 0.001 / call | sync | Returns Reddit mobile app home feed content including post metadata, author details, scores, and media links. Supports… |
| [`reddit/app/news-feed`](../models/reddit/app/news-feed.md) | 0.001 / call | sync | Returns news-related recommended content from the Reddit app, including current affairs discussions, with optional… |
| [`reddit/app/popular-feed`](../models/reddit/app/popular-feed.md) | 0.001 / call | sync | Returns trending and popular posts across Reddit with engagement metrics, subreddit details, and media metadata.… |
| [`reddit/app/post-comments`](../models/reddit/app/post-comments.md) | 0.001 / call (free quota) | sync | Returns comment trees for a specific Reddit post by its ID. Supports comment sorting by hot, new, top, best, or… |
| [`reddit/app/post-details`](../models/reddit/app/post-details.md) | 0.001 / call | sync | Returns detailed metadata for a Reddit post by ID, including engagement metrics, author info, and subreddit data.… |
| [`reddit/app/post-details-batch`](../models/reddit/app/post-details-batch.md) | 0.005 / call | sync | Returns detailed post data for up to five Reddit posts specified by ID. Supports optional comment context and… |
| [`reddit/app/post-details-batch-large`](../models/reddit/app/post-details-batch-large.md) | 0.025 / call | sync | Returns details for up to 30 Reddit posts in a single request using comma-separated post IDs. Supports optional… |
| [`reddit/app/search-typeahead`](../models/reddit/app/search-typeahead.md) | 0.001 / call | sync | Returns autocomplete suggestions for the Reddit search box based on typed input. Includes options to toggle adult… |
| [`reddit/app/subreddit-feed`](../models/reddit/app/subreddit-feed.md) | 0.001 / call | sync | Returns the post stream for a specified subreddit. Supports sorting methods, cursor pagination, and filters to exclude… |
| [`reddit/app/subreddit-info`](../models/reddit/app/subreddit-info.md) | 0.001 / call | sync | Returns detailed metadata for a Reddit subreddit, such as rules, descriptions, and app installations. Look up data by… |
| [`reddit/app/subreddit-post-channels`](../models/reddit/app/subreddit-post-channels.md) | 0.001 / call | sync | Returns post channel and flair details for a target subreddit. Supports custom sort methods and time range filters. |
| [`reddit/app/subreddit-settings`](../models/reddit/app/subreddit-settings.md) | 0.001 / call | sync | Returns settings and configuration details for a specified Reddit subreddit, including posting rules, flair settings,… |
| [`reddit/app/subreddit-style`](../models/reddit/app/subreddit-style.md) | 0.001 / call | sync | Returns rules, styling details, and moderator information for a designated Reddit subreddit. Accepts the subreddit… |
| [`reddit/app/trending-searches`](../models/reddit/app/trending-searches.md) | 0.001 / call | sync | Returns currently trending search queries and topics from the Reddit mobile application, with an option to clean and… |
| [`reddit/app/user-active-subreddits`](../models/reddit/app/user-active-subreddits.md) | 0.001 / call | sync | Returns a list of Reddit communities where a specified user participates most actively. Supports optional response… |
| [`reddit/app/user-comments`](../models/reddit/app/user-comments.md) | 0.001 / call | sync | Returns a list of comments submitted by a specified Reddit user. Supports multiple sorting options, customizable page… |
| [`reddit/app/user-posts`](../models/reddit/app/user-posts.md) | 0.001 / call | sync | Returns a list of posts submitted by a specified Reddit user. Results can be sorted by new, top, hot, or controversial… |
| [`reddit/app/user-profile`](../models/reddit/app/user-profile.md) | 0.001 / call | sync | Returns detailed profile information for a specified Reddit app user by username. Supports an optional flag to clean… |
| [`reddit/app/user-trophies`](../models/reddit/app/user-trophies.md) | 0.001 / call | sync | Returns a list of public trophies and achievements for a specified Reddit account. Users can supply a username and… |
| [`reddit/painpoint`](../models/reddit/painpoint.md) | examples: 0.108–0.324 | sync | Get pain point keywords, sentiment counts, and source discussions for any topic or product keyword on Reddit. |
| [`reddit/post`](../models/reddit/post.md) | ~0.0005 | sync | Fetch a single Reddit post by URL, including its full body text, score, comment count, upvote ratio, and subreddit, as… |
| [`reddit/post-comments`](../models/reddit/post-comments.md) | ~0.0006 | sync | List the comments on a Reddit post by URL (author, body, score, timestamp, parent comment). Replies carry the parentId… |
| [`reddit/post-transcript`](../models/reddit/post-transcript.md) | ~0.0012 | sync | Extract the spoken transcript from a Reddit video post by URL. |
| [`reddit/profile`](../models/reddit/profile.md) | ~0.0008 | sync | Fetch a Reddit user's public profile (karma split, post and comment counts, bio, avatar, account age) by username. |
| [`reddit/search`](../models/reddit/search.md) | 0.014286 / call | sync | Search Reddit posts by keyword with an optional continuation token. Use it to discover topic-related discussions or… |

Page 20 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-19.md) · [Next page](api-21.md)
