# SandBase data APIs · `linkedin/company-posts` to `nasdaq/stock-dividend-history`

Page 14 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-13.md) · [Next page](api-15.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`linkedin/company-posts`](../models/linkedin/company-posts.md) | ~0.0029 | sync | List a LinkedIn company page's recent posts by URL: full text, canonical link, publish date, author, engagement counts… |
| [`linkedin/company-posts-thin`](../models/linkedin/company-posts-thin.md) | ~0.0012 | sync | Post text and link only. No engagement counts, author details, media, or reaction breakdown - for those use… |
| [`linkedin/company-thin`](../models/linkedin/company-thin.md) | ~0.001 | sync | Basic company: name, description, employee count, industry, logo, website, tagline. No follower count, founded year,… |
| [`linkedin/group`](../models/linkedin/group.md) | ~0.0013 | sync | Fetch one LinkedIn group by URL or id: name, description, rules, member count, logo and cover image, creation date,… |
| [`linkedin/group-posts`](../models/linkedin/group-posts.md) | ~0.0026 | sync | List the posts in a LinkedIn group by group URL, newest first: full text, canonical link, publish date, author,… |
| [`linkedin/jobs`](../models/linkedin/jobs.md) | ~0.0195 | sync | Search LinkedIn job listings by title and location - full records with description, salary, applicant count,… |
| [`linkedin/jobs-thin`](../models/linkedin/jobs-thin.md) | ~0.00066 | sync | Cheap job index: title, company, location, posted date, URL. No description, salary, applicant counts, or seniority -… |
| [`linkedin/post`](../models/linkedin/post.md) | ~0.0008 | sync | Fetch a single LinkedIn post or article by URL (title, text, author, like and comment counts, publish date). |
| [`linkedin/post-comments`](../models/linkedin/post-comments.md) | ~0.0029 | sync | List comments on a LinkedIn post - full text, commenter name/URL/job title, timestamps, and engagement. |
| [`linkedin/post-reactions`](../models/linkedin/post-reactions.md) | ~0.0029 | sync | List who reacted to a LinkedIn post - reactor name, profile URL, job title, and reaction type. Lead-gen grade. |
| [`linkedin/post-transcript`](../models/linkedin/post-transcript.md) | ~0.0012 | sync | Get the spoken transcript of a LinkedIn video post by URL. |
| [`linkedin/profile-comments`](../models/linkedin/profile-comments.md) | ~0.0029 | sync | List the comments a LinkedIn member has left on other people's posts - the comment text, its permalink and timestamp,… |
| [`linkedin/profile-posts-full`](../models/linkedin/profile-posts-full.md) | ~0.005 | sync | Fetch recent public LinkedIn profile posts with enriched author, engagement, article, newsletter, media, annotation,… |
| [`linkedin/profile-posts-thin`](../models/linkedin/profile-posts-thin.md) | ~0.005 | sync | Fetch recent public LinkedIn profile posts with portable identity, author, engagement, article, image, video, and… |
| [`linkedin/profile-reactions`](../models/linkedin/profile-reactions.md) | ~0.0029 | sync | List the posts a LinkedIn member has reacted to - the reaction, its timestamp, and the full post it was made on with… |
| [`linkedin/search-companies`](../models/linkedin/search-companies.md) | ~0.005 | sync | Search LinkedIn companies by keyword with optional location filtering, returning normalized company records. |
| [`linkedin/search-groups`](../models/linkedin/search-groups.md) | ~0.0013 | sync | Search LinkedIn groups by keyword, 10 per page: group name, URL, member count, summary, and logo. |
| [`linkedin/search-leads`](../models/linkedin/search-leads.md) | ~0.07 | sync | LinkedIn lead search with Sales Navigator's search and filters: one call returns a page of up to 25 people matching a… |
| [`linkedin/search-posts`](../models/linkedin/search-posts.md) | ~0.0012 | sync | Search public LinkedIn posts by keyword (text, link, publish date). Results come from search-engine matches over… |
| [`linkedin/search-posts-full`](../models/linkedin/search-posts-full.md) | ~0.004 | sync | Search public LinkedIn posts with rich author, engagement, attachment, and poll details. |
| [`linkedin/search-profiles`](../models/linkedin/search-profiles.md) | ~0.198 | sync | Search LinkedIn profiles by keyword with optional location and job-title filters. Each match returns a full profile… |
| [`linkedin/search-profiles-thin`](../models/linkedin/search-profiles-thin.md) | ~0.036 | sync | Cheap people search: name/handle, headline, VANITY profile URL, location. No full profile or email - for full profiles… |
| [`linkedin/user-detail`](../models/linkedin/user-detail.md) | 0.028571 / call | sync | Get a LinkedIn profile by username, including documented core profile fields such as name and headline. Use it to… |
| [`linkedin/web-v2/company-posts`](../models/linkedin/web-v2/company-posts.md) | 0.05 / call | sync | Returns posts from a LinkedIn organization page using the company URL. Supports ordering by top or recent posts and… |
| [`linkedin/web-v2/company-profile`](../models/linkedin/web-v2/company-profile.md) | 0.008 / call | sync | Returns LinkedIn company profile details, including affiliated organizations, using a direct company page URL. |
| [`linkedin/web-v2/job-detail`](../models/linkedin/web-v2/job-detail.md) | 0.05 / call | sync | Returns detailed information for a specific LinkedIn job posting via its URL. Allows optional inclusion of required… |
| [`linkedin/web-v2/post-comments`](../models/linkedin/web-v2/post-comments.md) | 0.05 / call | sync | Returns comments for a specific LinkedIn post using its activity URN. Supports filtering by share URN, sorting by… |
| [`linkedin/web-v2/post-detail`](../models/linkedin/web-v2/post-detail.md) | 0.008 / call | sync | Returns content and metadata for a LinkedIn post or article using its web address. Works with both standard post and… |
| [`linkedin/web-v2/user-posts`](../models/linkedin/web-v2/user-posts.md) | 0.05 / call | sync | Retrieves a member's posts, commented posts, or reacted posts using their profile URL. Supports filtering by activity… |
| [`linkedin/web-v2/user-profile`](../models/linkedin/web-v2/user-profile.md) | 0.008 / call | sync | Retrieves public profile details for a LinkedIn member. Input the full profile link to look up member information. |
| [`linktree/profile`](../models/linktree/profile.md) | ~0.0011 | sync | Get a public Linktree page by URL: title, bio, picture, contact email, linked social accounts, and every link card… |
| [`lmarena/list-available-models`](../models/lmarena/list-available-models.md) | 0.01 / call | async | List all models available for direct interaction on LMArena, including their capabilities (input/output modalities),… |
| [`lobsters/active-stories`](../models/lobsters/active-stories.md) | 0.045 | sync | List active stories from Lobsters sorted by recent comments. Accepts an optional pagination token to retrieve… |
| [`lobsters/comments`](../models/lobsters/comments.md) | 0.001188 | sync | Get all comments from a Lobsters story in page order using a story URL or short code. |
| [`lobsters/domain-stories`](../models/lobsters/domain-stories.md) | 0.045 | sync | List Lobsters stories linking to a specific web domain, ordered from newest to oldest. |
| [`lobsters/latest-posts`](../models/lobsters/latest-posts.md) | 0.001188 | sync | List recent story submissions from the Lobsters newest feed in chronological site order using optional pagination… |
| [`lobsters/post-detail`](../models/lobsters/post-detail.md) | 0.001188 | sync | Get metadata, scores, tags, and external links for a single Lobsters story using its URL or short code. |
| [`lobsters/profile`](../models/lobsters/profile.md) | 0.001188 | sync | Get public profile information for a Lobsters user using their username or profile URL. |
| [`lobsters/tag-posts`](../models/lobsters/tag-posts.md) | 0.001188 | sync | List stories from Lobsters assigned to a specific tag in site display order. Requires a tag name and supports… |
| [`lobsters/tags`](../models/lobsters/tags.md) | 0.0045 | sync | List all topic tags on Lobsters with metadata including descriptions, categories, and permission flags. An optional… |
| [`lobsters/trending`](../models/lobsters/trending.md) | 0.001188 | sync | List hot stories from the Lobsters front page in current site order using an optional pagination token. |
| [`loopnet/broker-profile`](../models/loopnet/broker-profile.md) | 0.03 / call | async | Get broker profile and contact information including phone numbers, company name, and professional designations. The… |
| [`lowendtalk/category-posts`](../models/lowendtalk/category-posts.md) | 0.001188–0.00594 | sync | List recent discussions from a specific LowEndTalk category slug. Returns opening post contents, author usernames,… |
| [`lowendtalk/comments`](../models/lowendtalk/comments.md) | 0.001188 | sync | List comments from a LowEndTalk discussion using a thread link or discussion ID. |
| [`lowendtalk/latest-posts`](../models/lowendtalk/latest-posts.md) | 0.001188–0.00594 | sync | List recent discussions from LowEndTalk with opening post text, categories, and author details using optional… |
| [`lowendtalk/post-detail`](../models/lowendtalk/post-detail.md) | 0.001188 | sync | Get the title, opening post content, author, and timestamp of a LowEndTalk discussion by URL or discussion ID. |
| [`makerworld/get-maker`](../models/makerworld/get-maker.md) | ~0.01 | sync | When a design card or search result gave you a maker uid. |
| [`makerworld/get-model`](../models/makerworld/get-model.md) | ~0.01 | sync | After search_models, related_models or list_category returned a design id, or when the user pastes a… |
| [`makerworld/get-model-reviews`](../models/makerworld/get-model-reviews.md) | ~0.01 | sync | After get_model, to read what makers who printed the model report. |
| [`makerworld/list-category`](../models/makerworld/list-category.md) | ~0.01 | sync | For discovery without a keyword. |
| [`makerworld/related-models`](../models/makerworld/related-models.md) | ~0.01 | sync | To widen a shortlist from a known design id. |
| [`makerworld/search-makers`](../models/makerworld/search-makers.md) | ~0.01 | sync | To resolve a maker name to a uid for get_maker. |
| [`makerworld/search-models`](../models/makerworld/search-models.md) | ~0.01 | sync | Start here to find design ids from a product description. |
| [`maoyan/box-office-daily`](../models/maoyan/box-office-daily.md) | 0.159583 | sync | List the daily mainland China theatrical box office rankings, revenue shares, and market totals for a specified date.… |
| [`maoyan/box-office-realtime`](../models/maoyan/box-office-realtime.md) | 0.111584 | sync | Get current real-time mainland China theatrical box office charts and market totals from Maoyan Pro. |
| [`maoyan/cinema-detail`](../models/maoyan/cinema-detail.md) | 0.025001 | sync | Look up showtimes, ticket rates, movie schedules, and snack deals for a specified Maoyan cinema. |
| [`maoyan/cinema-filters`](../models/maoyan/cinema-filters.md) | 0.0045 | sync | Retrieve cinema filter options for a specified city, including brands, administrative districts, subway stations, hall… |
| [`maoyan/cinemas`](../models/maoyan/cinemas.md) | 0.045 | sync | List cinemas in a specific city with ticketing policies, minimum prices, and location details using a city ID. Filter… |
| [`maoyan/cities`](../models/maoyan/cities.md) | 0.0045 | sync | List all cities with cinema listings on Maoyan ordered by popularity, with an optional result limit. |
| [`maoyan/coming-soon`](../models/maoyan/coming-soon.md) | 0.304791 | sync | List all upcoming movies scheduled for release in a specific city on Maoyan, ordered by release date. |
| [`maoyan/comments`](../models/maoyan/comments.md) | 0.025001 | sync | List short reviews and ratings for a film on Maoyan using a movie identifier or film URL. Filter by latest entries or… |
| [`maoyan/most-expected`](../models/maoyan/most-expected.md) | 0.024 | sync | List upcoming theatrical releases ranked by user wish counts for a specified city on Maoyan. |
| [`maoyan/movie-box-office`](../models/maoyan/movie-box-office.md) | 0.045 | sync | Get daily mainland China box office revenue and performance figures for a movie using its Maoyan ID or web link. |
| [`maoyan/movie-cinema-filters`](../models/maoyan/movie-cinema-filters.md) | 0.0045 | sync | Get available cinema search filters for a specific film in a selected city and date. It returns counts and identifiers… |
| [`maoyan/movie-cinemas`](../models/maoyan/movie-cinemas.md) | 0.045 | sync | List cinemas screening a specific film within a selected city for a given date. Filter by format, hall type, brand,… |
| [`maoyan/movie-detail`](../models/maoyan/movie-detail.md) | 0.025001 | sync | Get detailed metadata, ratings, cast lists, and box office performance for a specific film on Maoyan using its… |
| [`maoyan/now-showing`](../models/maoyan/now-showing.md) | 0.045 | sync | List movies currently screening, on presale, or in preview screenings in a given city using its Maoyan city identifier. |
| [`maoyan/search`](../models/maoyan/search.md) | 0.045 | sync | Search Maoyan for movies, series, and shows matching a title keyword. Returns titles, ratings, cast, directors,… |
| [`maoyan/show-dates`](../models/maoyan/show-dates.md) | 0.0045 | sync | List upcoming showtime dates for a specific film in a selected city using Maoyan movie and city identifiers. |
| [`marketbeat/analyst-ratings`](../models/marketbeat/analyst-ratings.md) | 0.02 / call | async | Get historical monthly analyst rating counts and breakdown. Returns time series data with buy, hold, sell, strong buy… |
| [`marketbeat/competitors`](../models/marketbeat/competitors.md) | 0.01 / call | async | Get competitor comparison data for a stock. Returns multiple comparison tables covering earnings/valuation,… |
| [`marketbeat/earnings`](../models/marketbeat/earnings.md) | 0.01 / call | async | Get earnings estimates and historical earnings data including EPS estimates (low, high, average), number of analyst… |
| [`marketbeat/financial-statements`](../models/marketbeat/financial-statements.md) | 0.02 / call | async | Get financial statements including annual and quarterly income statements, cash flow statements, balance sheets, and… |
| [`marketbeat/insider-trades`](../models/marketbeat/insider-trades.md) | 0.01 / call | async | Get recent insider transactions for a stock including transaction dates, insider names, buy/sell actions, share… |
| [`marketbeat/institutional-ownership`](../models/marketbeat/institutional-ownership.md) | 0.01 / call | async | Get institutional ownership data including top institutional holders, their share positions, market value, portfolio… |
| [`marketbeat/marketrank`](../models/marketbeat/marketrank.md) | 0.01 / call | async | Get MarketRank scores and component details for a stock. Includes overall percentile score and individual category… |
| [`marketbeat/profitability-metrics`](../models/marketbeat/profitability-metrics.md) | 0.01 / call | async | Get key profitability, valuation, debt, and other financial metrics for a stock. Returns a flat key-value mapping of… |
| [`marketbeat/search-stocks`](../models/marketbeat/search-stocks.md) | 0.01 / call | async | Search for stock tickers by company name or symbol. Returns matching stocks with ticker, exchange, name, and URL path. |
| [`marketbeat/short-interest`](../models/marketbeat/short-interest.md) | 0.01 / call | async | Get short interest statistics and historical short interest data for a stock. Summary includes current short interest,… |
| [`marketbeat/stock-forecast`](../models/marketbeat/stock-forecast.md) | 0.01 / call | async | Get analyst forecast data including consensus rating breakdown over time periods, consensus comparison against sector… |
| [`marketbeat/stock-headlines`](../models/marketbeat/stock-headlines.md) | 0.01 / call | async | Get recent news headlines for a stock from various sources. Each headline includes the title, URL, relative date, and… |
| [`marketbeat/stock-overview`](../models/marketbeat/stock-overview.md) | 0.01 / call | async | Get comprehensive stock overview including current price, day change, key stats, company description, and company… |
| [`mastodon/custom-emojis`](../models/mastodon/custom-emojis.md) | 0.0045 | sync | List custom emojis available on a specified Mastodon server along with their categories, image links, and shortcodes.… |
| [`mastodon/featured-tags`](../models/mastodon/featured-tags.md) | 0.045 | sync | List the featured hashtags pinned to a Mastodon user profile along with post counts for each tag. Provide a username,… |
| [`mastodon/fediverse-stats`](../models/mastodon/fediverse-stats.md) | 0.045 | sync | Retrieve network-wide metrics for Mastodon, including server counts, total accounts, and active users over time or… |
| [`mastodon/followers`](../models/mastodon/followers.md) | 0.005 | sync | List accounts following a designated Mastodon profile along with their account metadata and metrics. Supply an account… |
| [`mastodon/following`](../models/mastodon/following.md) | 0.005 | sync | List the accounts that a target Mastodon user follows, along with their profile details and engagement metrics.… |
| [`mastodon/hashtag`](../models/mastodon/hashtag.md) | 0.002084–0.01042 | sync | Get public posts tagged with a specific hashtag from a target Mastodon instance. Provide a hashtag without the hash… |
| [`mastodon/hashtag-detail`](../models/mastodon/hashtag-detail.md) | 0.001 | sync | Look up seven-day post volumes and distinct account totals for a specified hashtag on a Mastodon server. Returns… |
| [`mastodon/instance-activity`](../models/mastodon/instance-activity.md) | 0.045 | sync | Get weekly usage metrics for a specified Mastodon server, including counts for logins, posts, and new user… |
| [`mastodon/likers`](../models/mastodon/likers.md) | 0.005 | sync | List accounts that favourited a specific Mastodon post using its numeric ID or public web link. |
| [`mastodon/poll-detail`](../models/mastodon/poll-detail.md) | 0.001 | sync | Get voting tallies, option breakdowns, voter counts, and expiration data for a specific Mastodon poll using its poll ID. |
| [`mastodon/post-detail`](../models/mastodon/post-detail.md) | 0.001 | sync | Get engagement metrics, text content, author data, and mentions for a specific Mastodon post using its ID or URL. |
| [`mastodon/post-edits`](../models/mastodon/post-edits.md) | 0.005021 | sync | Get the complete revision history for a Mastodon post, ordered from oldest to newest version. Accepts a numeric post… |
| [`mastodon/post-thread`](../models/mastodon/post-thread.md) | 0.001 | sync | Fetch a specific Mastodon post along with its entire conversation context, including parent posts and reply threads.… |
| [`mastodon/posts-batch`](../models/mastodon/posts-batch.md) | 0.005021 | sync | Retrieve full post details, engagement statistics, and author information for up to 20 Mastodon post IDs from a… |
| [`mastodon/profile`](../models/mastodon/profile.md) | 0.002084 | sync | Get profile metadata, statistics, and bio details for a specific Mastodon user handle and instance. |
| [`mastodon/profiles-batch`](../models/mastodon/profiles-batch.md) | 0.005021 | sync | Look up full profile details for up to 20 accounts on a given Mastodon server using their account IDs. |
| [`mastodon/reposters`](../models/mastodon/reposters.md) | 0.005 | sync | List Mastodon accounts that boosted or reblogged a specific post using its ID or direct link. |
| [`mastodon/search`](../models/mastodon/search.md) | 0.005021 | sync | Search for Mastodon accounts or hashtags matching a specific keyword on a chosen server instance. |
| [`mastodon/servers`](../models/mastodon/servers.md) | 0.012605 | sync | List Mastodon instances listed in the project directory filtered by category, language, or search terms. |
| [`mastodon/timeline`](../models/mastodon/timeline.md) | 0.002084–0.01042 | sync | List recent public posts from a specified Mastodon instance timeline. Accepts an instance domain, a result limit, and… |
| [`mastodon/trending`](../models/mastodon/trending.md) | 0.002084–0.01042 | sync | List currently trending posts from a chosen Mastodon instance. Accepts an optional instance domain, result limit, and… |
| [`mastodon/user-posts`](../models/mastodon/user-posts.md) | 0.002084–0.01042 | sync | Retrieve public status changes from a specified Mastodon account. Provide an account handle and an optional instance… |
| [`medium/article-detail`](../models/medium/article-detail.md) | 0.002374 | sync | Retrieve full article text, metadata, author details, and engagement counts for a single Medium story using its URL or… |
| [`medium/comments`](../models/medium/comments.md) | 0.025001 | sync | Get up to 25 reader responses and engagement metrics for a Medium story using its URL or story ID. |
| [`medium/followers`](../models/medium/followers.md) | 0.009291 | sync | List accounts that follow a specified Medium author or publication using their username or profile URL. |
| [`medium/following`](../models/medium/following.md) | 0.009291 | sync | List the accounts that a specific Medium author follows using their username or profile link. |
| [`medium/profile`](../models/medium/profile.md) | 0.002374 | sync | Look up public profile details for a Medium user using their username or profile link. |
| [`medium/publication`](../models/medium/publication.md) | 0.002084–0.006252 | sync | Retrieve articles from a specified Medium publication using its slug or URL. |
| [`medium/publication-info`](../models/medium/publication-info.md) | 0.009 | sync | Get profile and metadata for a Medium publication using its slug, URL, or custom domain. Returns details such as… |
| [`medium/publication-search`](../models/medium/publication-search.md) | 0.045 | sync | Search Medium publications by keyword and retrieve matching publication profiles, subscriber counts, and identifiers. |
| [`medium/related-tags`](../models/medium/related-tags.md) | 0.0045 | sync | List topics related to a specific Medium tag along with follower counts and post totals. |
| [`medium/search`](../models/medium/search.md) | 0.023876 | sync | Search Medium stories matching a keyword and retrieve article metadata including titles, excerpts, authors, and… |
| [`medium/tag`](../models/medium/tag.md) | 0.002084–0.006252 | sync | List articles categorized under a specific Medium topic tag. Provide a tag slug to retrieve article titles, excerpts,… |
| [`medium/tag-info`](../models/medium/tag-info.md) | 0.001 | sync | Look up follower and post counts for a specific Medium topic using its tag slug or URL. |
| [`medium/tag-search`](../models/medium/tag-search.md) | 0.0045 | sync | Search Medium topics and tags matching a keyword query. Returns matching topic records with their follower counts,… |
| [`medium/user-posts`](../models/medium/user-posts.md) | 0.002084–0.006252 | sync | List articles posted by a specific Medium user along with engagement counts and body text using their username or… |
| [`medium/user-search`](../models/medium/user-search.md) | 0.003708 | sync | Search for Medium authors matching a query keyword. Returns author profiles with follower counts, biographies, and… |
| [`meijer/scrape/product`](../models/meijer/scrape/product.md) | 0.01 / call | async | Extract structured data from a Meijer product page URL: price, availability and product details, optionally localized… |
| [`meituan/cities`](../models/meituan/cities.md) | 0.006 | sync | List all cities available on Meituan along with their IDs, geographic coordinates, pinyin, and operational status.… |
| [`meituan/city-areas`](../models/meituan/city-areas.md) | 0.006 | sync | List administrative districts and commercial business areas for a given Meituan city using its numeric city ID. |
| [`meituan/food-filters`](../models/meituan/food-filters.md) | 0.0045 | sync | Look up restaurant and food venue counts for a Meituan city broken down by district, business area, metro line, and… |
| [`meituan/must-eat-cities`](../models/meituan/must-eat-cities.md) | 0.0045 | sync | List all domestic and international cities featured on the current year's Meituan Must-Eat List along with their city… |
| [`meituan/must-eat-list`](../models/meituan/must-eat-list.md) | 0.045 | sync | List all restaurants featured on Meituan's annual Must-Eat List for a designated city using its city ID. |
| [`meituan/must-play-cities`](../models/meituan/must-play-cities.md) | 0.0045 | sync | List domestic and international cities featured on Meituan's annual Must-Play List of attractions, venues, and… |
| [`meituan/must-play-list`](../models/meituan/must-play-list.md) | 0.045 | sync | List all attractions, entertainment venues, and sights featured on the annual Must-Play list for a specified city. |
| [`meituan/shop-detail`](../models/meituan/shop-detail.md) | 0.025001 | sync | Retrieve profile details, locations, operational hours, ratings, vouchers, and active deals for a Meituan shop using… |
| [`meituan/shop-photos`](../models/meituan/shop-photos.md) | 0.025001 | sync | List photos from a Meituan merchant album by providing a shop ID or store link. |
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

Page 14 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-13.md) · [Next page](api-15.md)
