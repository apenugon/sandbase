# SandBase data APIs · `leboncoin/search` to `mastodon/servers`

Page 16 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-15.md) · [Next page](api-17.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`leboncoin/search`](../models/leboncoin/search.md) | ~0.004 | sync | Finding second-hand goods, used cars, homes to buy or rent, commercial premises or businesses for sale in France,… |
| [`lemmy/comment-detail`](../models/lemmy/comment-detail.md) | example: 0.001 | sync | Get metadata and content for a single Lemmy comment using its ID or link. Returns the comment text, vote scores, reply… |
| [`lemmy/comment-replies`](../models/lemmy/comment-replies.md) | example: 0.004791 | sync | Get a Lemmy comment and its nested replies up to eight levels deep using a comment ID or link. |
| [`lemmy/comments`](../models/lemmy/comments.md) | examples: 0.002084–0.04168 | sync | List comments from posts within a specified Lemmy community. It accepts a community name and optional parameters for… |
| [`lemmy/communities`](../models/lemmy/communities.md) | example: 0.006 | sync | List communities discovered or hosted by a Lemmy instance with engagement statistics and metadata. Filter by scope and… |
| [`lemmy/community`](../models/lemmy/community.md) | examples: 0.002084–0.02084 | sync | List posts from a specified Lemmy community with sorting and pagination options. Accepts community names or… |
| [`lemmy/community-detail`](../models/lemmy/community-detail.md) | example: 0.001 | sync | Look up metadata, membership stats, and moderation rosters for a specific Lemmy community using its handle and server… |
| [`lemmy/federated-instances`](../models/lemmy/federated-instances.md) | example: 0.012605 | sync | List the servers that a Lemmy instance links to or blocks, with filtering options for domain keywords. |
| [`lemmy/feed`](../models/lemmy/feed.md) | examples: 0.002084–0.01042 | sync | List posts from a Lemmy instance feed with options to filter by sort order and score time window. |
| [`lemmy/post-comments`](../models/lemmy/post-comments.md) | example: 0.004188 | sync | List comments on a specific Lemmy post, including replies, author profiles, and vote counts. Requires a post ID or… |
| [`lemmy/post-detail`](../models/lemmy/post-detail.md) | example: 0.001 | sync | Get detailed information about an individual Lemmy post, including vote counts, community data, author metadata, and… |
| [`lemmy/profile`](../models/lemmy/profile.md) | example: 0.001 | sync | Look up account metadata for a Lemmy user, including bio, activity counts, and recent posts and comments. Requires a… |
| [`lemmy/search`](../models/lemmy/search.md) | examples: 0.002084–0.02084 | sync | Search Lemmy posts across federated instances by keyword. Returns matching posts with engagement metrics, community… |
| [`lemmy/user-comments`](../models/lemmy/user-comments.md) | example: 0.004188 | sync | List comments submitted by a specified Lemmy user across federated communities. Takes a username with its server or a… |
| [`lemmy/user-posts`](../models/lemmy/user-posts.md) | example: 0.006 | sync | List submissions submitted by a specific Lemmy user across federated instances. Accepts a username or profile URL and… |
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
| [`linkedin/company-posts`](../models/linkedin/company-posts.md) | ~0.0029 | sync | List a LinkedIn company page's recent posts by URL: full text, canonical link, publish date, author, engagement counts… |
| [`linkedin/company-posts-thin`](../models/linkedin/company-posts-thin.md) | ~0.0012 | sync | Post text and link only. No engagement counts, author details, media, or reaction breakdown - for those use… |
| [`linkedin/company-thin`](../models/linkedin/company-thin.md) | ~0.001 | sync | Basic company: name, description, employee count, industry, logo, website, tagline. No follower count, founded year,… |
| [`linkedin/followers`](../models/linkedin/followers.md) | example: 0.001 | sync | Look up the total follower count and profile metadata for a LinkedIn personal profile or company page using an account… |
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
| [`lobsters/active-stories`](../models/lobsters/active-stories.md) | example: 0.045 | sync | List active stories from Lobsters sorted by recent comments. Accepts an optional pagination token to retrieve… |
| [`lobsters/comments`](../models/lobsters/comments.md) | example: 0.001188 | sync | Get all comments from a Lobsters story in page order using a story URL or short code. |
| [`lobsters/domain-stories`](../models/lobsters/domain-stories.md) | example: 0.045 | sync | List Lobsters stories linking to a specific web domain, ordered from newest to oldest. |
| [`lobsters/latest-posts`](../models/lobsters/latest-posts.md) | example: 0.001188 | sync | List recent story submissions from the Lobsters newest feed in chronological site order using optional pagination… |
| [`lobsters/post-detail`](../models/lobsters/post-detail.md) | example: 0.001188 | sync | Get metadata, scores, tags, and external links for a single Lobsters story using its URL or short code. |
| [`lobsters/profile`](../models/lobsters/profile.md) | example: 0.001188 | sync | Get public profile information for a Lobsters user using their username or profile URL. |
| [`lobsters/tag-posts`](../models/lobsters/tag-posts.md) | example: 0.001188 | sync | List stories from Lobsters assigned to a specific tag in site display order. Requires a tag name and supports… |
| [`lobsters/tags`](../models/lobsters/tags.md) | example: 0.0045 | sync | List all topic tags on Lobsters with metadata including descriptions, categories, and permission flags. An optional… |
| [`lobsters/trending`](../models/lobsters/trending.md) | example: 0.001188 | sync | List hot stories from the Lobsters front page in current site order using an optional pagination token. |
| [`loopnet/broker-profile`](../models/loopnet/broker-profile.md) | 0.03 / call | async | Get broker profile and contact information including phone numbers, company name, and professional designations. The… |
| [`lowendtalk/category-posts`](../models/lowendtalk/category-posts.md) | examples: 0.001188–0.00594 | sync | List recent discussions from a specific LowEndTalk category slug. Returns opening post contents, author usernames,… |
| [`lowendtalk/comments`](../models/lowendtalk/comments.md) | example: 0.001188 | sync | List comments from a LowEndTalk discussion using a thread link or discussion ID. |
| [`lowendtalk/latest-posts`](../models/lowendtalk/latest-posts.md) | examples: 0.001188–0.00594 | sync | List recent discussions from LowEndTalk with opening post text, categories, and author details using optional… |
| [`lowendtalk/post-detail`](../models/lowendtalk/post-detail.md) | example: 0.001188 | sync | Get the title, opening post content, author, and timestamp of a LowEndTalk discussion by URL or discussion ID. |
| [`lowes/search`](../models/lowes/search.md) | 0.01 / call | sync | Search product listings across Lowes.com using search queries, location constraints, and category filters. Returns… |
| [`makerworld/get-maker`](../models/makerworld/get-maker.md) | ~0.01 | sync | When a design card or search result gave you a maker uid. |
| [`makerworld/get-model`](../models/makerworld/get-model.md) | ~0.01 | sync | After search_models, related_models or list_category returned a design id, or when the user pastes a… |
| [`makerworld/get-model-reviews`](../models/makerworld/get-model-reviews.md) | ~0.01 | sync | After get_model, to read what makers who printed the model report. |
| [`makerworld/list-category`](../models/makerworld/list-category.md) | ~0.01 | sync | For discovery without a keyword. |
| [`makerworld/related-models`](../models/makerworld/related-models.md) | ~0.01 | sync | To widen a shortlist from a known design id. |
| [`makerworld/search-makers`](../models/makerworld/search-makers.md) | ~0.01 | sync | To resolve a maker name to a uid for get_maker. |
| [`makerworld/search-models`](../models/makerworld/search-models.md) | ~0.01 | sync | Start here to find design ids from a product description. |
| [`maoyan/box-office-daily`](../models/maoyan/box-office-daily.md) | example: 0.159583 | sync | List the daily mainland China theatrical box office rankings, revenue shares, and market totals for a specified date.… |
| [`maoyan/box-office-realtime`](../models/maoyan/box-office-realtime.md) | example: 0.111584 | sync | Get current real-time mainland China theatrical box office charts and market totals from Maoyan Pro. |
| [`maoyan/cinema-detail`](../models/maoyan/cinema-detail.md) | example: 0.025001 | sync | Look up showtimes, ticket rates, movie schedules, and snack deals for a specified Maoyan cinema. |
| [`maoyan/cinema-filters`](../models/maoyan/cinema-filters.md) | example: 0.0045 | sync | Retrieve cinema filter options for a specified city, including brands, administrative districts, subway stations, hall… |
| [`maoyan/cinemas`](../models/maoyan/cinemas.md) | example: 0.045 | sync | List cinemas in a specific city with ticketing policies, minimum prices, and location details using a city ID. Filter… |
| [`maoyan/cities`](../models/maoyan/cities.md) | example: 0.0045 | sync | List all cities with cinema listings on Maoyan ordered by popularity, with an optional result limit. |
| [`maoyan/coming-soon`](../models/maoyan/coming-soon.md) | example: 0.304791 | sync | List all upcoming movies scheduled for release in a specific city on Maoyan, ordered by release date. |
| [`maoyan/comments`](../models/maoyan/comments.md) | example: 0.025001 | sync | List short reviews and ratings for a film on Maoyan using a movie identifier or film URL. Filter by latest entries or… |
| [`maoyan/most-expected`](../models/maoyan/most-expected.md) | example: 0.024 | sync | List upcoming theatrical releases ranked by user wish counts for a specified city on Maoyan. |
| [`maoyan/movie-box-office`](../models/maoyan/movie-box-office.md) | example: 0.045 | sync | Get daily mainland China box office revenue and performance figures for a movie using its Maoyan ID or web link. |
| [`maoyan/movie-cinema-filters`](../models/maoyan/movie-cinema-filters.md) | example: 0.0045 | sync | Get available cinema search filters for a specific film in a selected city and date. It returns counts and identifiers… |
| [`maoyan/movie-cinemas`](../models/maoyan/movie-cinemas.md) | example: 0.045 | sync | List cinemas screening a specific film within a selected city for a given date. Filter by format, hall type, brand,… |
| [`maoyan/movie-detail`](../models/maoyan/movie-detail.md) | example: 0.025001 | sync | Get detailed metadata, ratings, cast lists, and box office performance for a specific film on Maoyan using its… |
| [`maoyan/now-showing`](../models/maoyan/now-showing.md) | example: 0.045 | sync | List movies currently screening, on presale, or in preview screenings in a given city using its Maoyan city identifier. |
| [`maoyan/search`](../models/maoyan/search.md) | example: 0.045 | sync | Search Maoyan for movies, series, and shows matching a title keyword. Returns titles, ratings, cast, directors,… |
| [`maoyan/show-dates`](../models/maoyan/show-dates.md) | example: 0.0045 | sync | List upcoming showtime dates for a specific film in a selected city using Maoyan movie and city identifiers. |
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
| [`mastodon/custom-emojis`](../models/mastodon/custom-emojis.md) | example: 0.0045 | sync | List custom emojis available on a specified Mastodon server along with their categories, image links, and shortcodes.… |
| [`mastodon/featured-tags`](../models/mastodon/featured-tags.md) | example: 0.045 | sync | List the featured hashtags pinned to a Mastodon user profile along with post counts for each tag. Provide a username,… |
| [`mastodon/fediverse-stats`](../models/mastodon/fediverse-stats.md) | example: 0.045 | sync | Retrieve network-wide metrics for Mastodon, including server counts, total accounts, and active users over time or… |
| [`mastodon/followers`](../models/mastodon/followers.md) | example: 0.005 | sync | List accounts following a designated Mastodon profile along with their account metadata and metrics. Supply an account… |
| [`mastodon/following`](../models/mastodon/following.md) | example: 0.005 | sync | List the accounts that a target Mastodon user follows, along with their profile details and engagement metrics.… |
| [`mastodon/hashtag`](../models/mastodon/hashtag.md) | examples: 0.002084–0.01042 | sync | Get public posts tagged with a specific hashtag from a target Mastodon instance. Provide a hashtag without the hash… |
| [`mastodon/hashtag-detail`](../models/mastodon/hashtag-detail.md) | example: 0.001 | sync | Look up seven-day post volumes and distinct account totals for a specified hashtag on a Mastodon server. Returns… |
| [`mastodon/instance-activity`](../models/mastodon/instance-activity.md) | example: 0.045 | sync | Get weekly usage metrics for a specified Mastodon server, including counts for logins, posts, and new user… |
| [`mastodon/likers`](../models/mastodon/likers.md) | example: 0.005 | sync | List accounts that favourited a specific Mastodon post using its numeric ID or public web link. |
| [`mastodon/poll-detail`](../models/mastodon/poll-detail.md) | example: 0.001 | sync | Get voting tallies, option breakdowns, voter counts, and expiration data for a specific Mastodon poll using its poll ID. |
| [`mastodon/post-detail`](../models/mastodon/post-detail.md) | example: 0.001 | sync | Get engagement metrics, text content, author data, and mentions for a specific Mastodon post using its ID or URL. |
| [`mastodon/post-edits`](../models/mastodon/post-edits.md) | example: 0.005021 | sync | Get the complete revision history for a Mastodon post, ordered from oldest to newest version. Accepts a numeric post… |
| [`mastodon/post-thread`](../models/mastodon/post-thread.md) | example: 0.001 | sync | Fetch a specific Mastodon post along with its entire conversation context, including parent posts and reply threads.… |
| [`mastodon/posts-batch`](../models/mastodon/posts-batch.md) | example: 0.005021 | sync | Retrieve full post details, engagement statistics, and author information for up to 20 Mastodon post IDs from a… |
| [`mastodon/profile`](../models/mastodon/profile.md) | example: 0.002084 | sync | Get profile metadata, statistics, and bio details for a specific Mastodon user handle and instance. |
| [`mastodon/profiles-batch`](../models/mastodon/profiles-batch.md) | example: 0.005021 | sync | Look up full profile details for up to 20 accounts on a given Mastodon server using their account IDs. |
| [`mastodon/reposters`](../models/mastodon/reposters.md) | example: 0.005 | sync | List Mastodon accounts that boosted or reblogged a specific post using its ID or direct link. |
| [`mastodon/search`](../models/mastodon/search.md) | example: 0.005021 | sync | Search for Mastodon accounts or hashtags matching a specific keyword on a chosen server instance. |
| [`mastodon/servers`](../models/mastodon/servers.md) | example: 0.012605 | sync | List Mastodon instances listed in the project directory filtered by category, language, or search terms. |

Page 16 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-15.md) · [Next page](api-17.md)
