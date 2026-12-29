# SandBase data APIs · `reddit/search-comments` to `shop-app/merchant-info`

Page 21 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-20.md) · [Next page](api-22.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`reddit/search-comments`](../models/reddit/search-comments.md) | ~0.00282 | sync | Search Reddit comments across all subreddits by keyword and retrieve comment text, author, score, and associated post… |
| [`reddit/subreddit-details`](../models/reddit/subreddit-details.md) | ~0.00038 | sync | Fetch a subreddit's metadata (weekly active users, description, and category). |
| [`reddit/subreddit-posts`](../models/reddit/subreddit-posts.md) | ~0.00038 | sync | Fetch posts from a subreddit listing (hot, new, or top). |
| [`reddit/subreddit-rules`](../models/reddit/subreddit-rules.md) | ~0.00282 | sync | Get posting and commenting rules for a specified subreddit, including rule titles, detailed descriptions, and target… |
| [`reddit/subreddit-search`](../models/reddit/subreddit-search.md) | ~0.00035 | sync | Search posts within a single subreddit by query, sort, and timeframe. |
| [`reddit/trending-posts`](../models/reddit/trending-posts.md) | ~0.0003 | sync | Get currently trending Reddit posts across all subreddits with stable cursor pagination. |
| [`reddit/user-comments`](../models/reddit/user-comments.md) | ~0.0006 | sync | List a Reddit user's comments by username, sorted by new, top, hot, or controversial, with the parent post title and… |
| [`reddit/user-posts`](../models/reddit/user-posts.md) | ~0.00038 | sync | List a Reddit user's posts by username, sorted by new, top, hot, or controversial, with cursor pagination. |
| [`redfin/property`](../models/redfin/property.md) | ~0.0008 | sync | Fetch full details for a single Redfin home by its listing URL (price, beds, baths, square feet, address, listing… |
| [`redfin/search`](../models/redfin/search.md) | 0.00015 / call | async | Search Redfin home listings by region, map bounds or search URL with price, beds, baths, size, status and property… |
| [`researchgate/publications`](../models/researchgate/publications.md) | 0.01 / call | sync | Search for research papers, books, and articles on ResearchGate using text queries and boolean operators. Returns… |
| [`resident-advisor/areas`](../models/resident-advisor/areas.md) | ~0.01 | sync | First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city. |
| [`resident-advisor/artist`](../models/resident-advisor/artist.md) | ~0.01 | sync | You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}`… |
| [`resident-advisor/event`](../models/resident-advisor/event.md) | ~0.01 | sync | You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and… |
| [`resident-advisor/events`](../models/resident-advisor/events.md) | ~0.01 | sync | Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets. |
| [`resident-advisor/search`](../models/resident-advisor/search.md) | ~0.01 | sync | You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or… |
| [`resident-advisor/venue`](../models/resident-advisor/venue.md) | ~0.01 | sync | You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the… |
| [`roblox/badges`](../models/roblox/badges.md) | ~0.002 | sync | Which badges a Roblox game awards and how many players earned each, as a proxy for player progress and engagement. |
| [`roblox/charts`](../models/roblox/charts.md) | ~0.002 | sync | Which Roblox games are the most played, trending, top earning or top rated right now, with live player counts, overall… |
| [`roblox/creator`](../models/roblox/creator.md) | ~0.002 | sync | Who is behind a Roblox game or studio: a creator's or group's profile, member count, and the list of experiences they… |
| [`roblox/creator-search`](../models/roblox/creator-search.md) | ~0.002 | sync | Find a Roblox creator, player or studio group by name to get its id for the creator function. |
| [`roblox/experience`](../models/roblox/experience.md) | ~0.002 | sync | Stats and details for a specific Roblox game: how many are playing now, total visits, favorites, rating, who made it,… |
| [`roblox/game-passes`](../models/roblox/game-passes.md) | ~0.002 | sync | What a Roblox game sells and for how many Robux: VIP passes, perks and their prices. |
| [`roblox/marketplace-item`](../models/roblox/marketplace-item.md) | ~0.002 | sync | Price and details of a specific Roblox avatar item or bundle, including what a limited item resells for. |
| [`roblox/marketplace-search`](../models/roblox/marketplace-search.md) | ~0.002 | sync | Find Roblox avatar items or bundles and their Robux prices, popularity and limited status. |
| [`roblox/search`](../models/roblox/search.md) | ~0.002 | sync | Find Roblox games about a topic or by name (tower defense, obby, Adopt Me) and see how many are playing each. |
| [`rumble/comments`](../models/rumble/comments.md) | example: 0.002084 | sync | List comments and replies for a specific Rumble video URL. Returns author profiles, interaction counts, timestamps,… |
| [`rumble/profile`](../models/rumble/profile.md) | example: 0.002084 | sync | Fetch channel metadata, user profile metrics, or video details using a direct Rumble URL. |
| [`rumble/search`](../models/rumble/search.md) | examples: 0.002084–0.006252 | sync | Search Rumble for videos matching a keyword query. Returns video metadata, author details, engagement counts, and… |
| [`rumble/trending`](../models/rumble/trending.md) | examples: 0.002084–0.006252 | sync | List trending videos on Rumble filtered by time period and sorted by engagement metrics. |
| [`rumble/user-posts`](../models/rumble/user-posts.md) | examples: 0.002084–0.01042 | sync | List video posts and engagement metrics from a specified Rumble channel URL. |
| [`rumble/video`](../models/rumble/video.md) | example: 0.002084 | sync | Look up comprehensive metadata, engagement stats, and uploader details for a specific Rumble video using its web… |
| [`sam-gov/detail`](../models/sam-gov/detail.md) | ~0.01 | sync | Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in… |
| [`sam-gov/entities-changes`](../models/sam-gov/entities-changes.md) | ~0.01 | sync | Collect registrations updated since the last run. |
| [`sam-gov/entities-get`](../models/sam-gov/entities-get.md) | ~0.01 | sync | You have UEIs or CAGE codes and want the registration records. |
| [`sam-gov/entities-search`](../models/sam-gov/entities-search.md) | ~0.01 | sync | Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE. |
| [`sam-gov/entities-status`](../models/sam-gov/entities-status.md) | ~0.01 | sync | Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before… |
| [`sam-gov/exclusions-get`](../models/sam-gov/exclusions-get.md) | ~0.01 | sync | Look up one exclusion record, or check whether a registrant is excluded. |
| [`sam-gov/exclusions-list`](../models/sam-gov/exclusions-list.md) | ~0.01 | sync | Collect every active exclusion, or one classification, in pages. |
| [`sam-gov/exclusions-status`](../models/sam-gov/exclusions-status.md) | ~0.01 | sync | Check for a new daily exclusions snapshot before exclusions_list, or to pin a publication. |
| [`sam-gov/search`](../models/sam-gov/search.md) | ~0.01 | sync | Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations,… |
| [`sams-club/product`](../models/sams-club/product.md) | ~0.00319 | sync | Fetch a SamsClub.com product by URL and get title, member price, stock, brand, model, UPC, rating, description, and… |
| [`sams-club/search`](../models/sams-club/search.md) | ~0.00319 | sync | Search SamsClub.com by keyword with optional sort, price-range, and page filters and get title, member price, stock,… |
| [`sandbase/image-to-prompt`](../models/sandbase/image-to-prompt.md) | example: 0.003 | sync | Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain… |
| [`sandbase/video-to-prompt`](../models/sandbase/video-to-prompt.md) | example: 0.01 | sync | Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list. |
| [`scholar/search-mixed`](../models/scholar/search-mixed.md) | 0.0036 / call | sync | Returns scholarly and academic search results matching a query. Supports filtering by publication year range and… |
| [`scholar/search-scholar`](../models/scholar/search-scholar.md) | 0.0036 / call | sync | Search academic papers on Google Scholar: titles, authors, links, citation counts and snippets, with publication-year… |
| [`scholar/search-web`](../models/scholar/search-web.md) | 0.0036 / call | sync | Returns web search results tailored to academic and research topics. Supports filtering by publication year ranges and… |
| [`scrapecreators/bluesky-post`](../models/scrapecreators/bluesky-post.md) | ~0.002 | sync | Fetches a single Bluesky post by URL, returning the post's record text, author info, embed content, replyCount,… |
| [`scrapecreators/bluesky-user-posts`](../models/scrapecreators/bluesky-user-posts.md) | ~0.002 | sync | Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed… |
| [`scrapecreators/facebook-group-posts`](../models/scrapecreators/facebook-group-posts.md) | ~0.002 | sync | Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations. |
| [`scrapecreators/facebook-post`](../models/scrapecreators/facebook-post.md) | ~0.002 | sync | Retrieves a single public Facebook post or reel by URL. |
| [`scrapecreators/facebook-post-comments`](../models/scrapecreators/facebook-post-comments.md) | ~0.002 | sync | Fetches comments from a Facebook post or reel with cursor-based pagination. |
| [`scrapecreators/facebook-profile-posts`](../models/scrapecreators/facebook-profile-posts.md) | ~0.002 | sync | Returns publicly visible Facebook profile posts, limited to 3 posts per page due to API limitations. |
| [`scrapecreators/facebook-profile-reels`](../models/scrapecreators/facebook-profile-reels.md) | ~0.002 | sync | Fetches up to 10 reels per request from a public Facebook page. |
| [`scrapecreators/instagram-hashtag-posts`](../models/scrapecreators/instagram-hashtag-posts.md) | ~0.002 | sync | Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date… |
| [`scrapecreators/instagram-post`](../models/scrapecreators/instagram-post.md) | ~0.002 | sync | Fetches detailed metadata for a single Instagram post or reel by shortcode or URL. |
| [`scrapecreators/instagram-post-comments`](../models/scrapecreators/instagram-post-comments.md) | ~0.002 | sync | Retrieves comments on a public Instagram post or reel. |
| [`scrapecreators/instagram-search-reels`](../models/scrapecreators/instagram-search-reels.md) | ~0.002 | sync | Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters… |
| [`scrapecreators/instagram-user-posts`](../models/scrapecreators/instagram-user-posts.md) | ~0.002 | sync | Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels. |
| [`scrapecreators/instagram-user-reels`](../models/scrapecreators/instagram-user-reels.md) | ~0.002 | sync | Returns a paginated list of a user's public Instagram reels (short-form videos). |
| [`scrapecreators/linkedin-company-posts`](../models/scrapecreators/linkedin-company-posts.md) | ~0.002 | sync | Retrieves paginated posts from a LinkedIn company or school page, including each post's URL, ID, publication date, and… |
| [`scrapecreators/linkedin-search-posts`](../models/scrapecreators/linkedin-search-posts.md) | ~0.002 | sync | Finds public LinkedIn posts, feed updates, and Pulse articles by keyword using Google Search, then returns post… |
| [`scrapecreators/pinterest-board`](../models/scrapecreators/pinterest-board.md) | ~0.002 | sync | Fetches a paginated list of pins from a Pinterest board by URL, returning each pin's id, description, title, images,… |
| [`scrapecreators/pinterest-pin`](../models/scrapecreators/pinterest-pin.md) | ~0.002 | sync | Fetches detailed information about a single Pinterest pin by URL, returning title, description, link, dominantColor,… |
| [`scrapecreators/pinterest-search-pins`](../models/scrapecreators/pinterest-search-pins.md) | ~0.002 | sync | Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link,… |
| [`scrapecreators/reddit-post-comments`](../models/scrapecreators/reddit-post-comments.md) | ~0.002 | sync | Retrieves comments and post details from a Reddit post by URL. |
| [`scrapecreators/reddit-search-posts`](../models/scrapecreators/reddit-search-posts.md) | ~0.002 | sync | Searches across all of Reddit for posts or comments matching a query. |
| [`scrapecreators/reddit-subreddit-posts`](../models/scrapecreators/reddit-subreddit-posts.md) | ~0.002 | sync | Fetches posts from a subreddit with sorting and filtering options. |
| [`scrapecreators/threads-post`](../models/scrapecreators/threads-post.md) | ~0.002 | sync | Fetches a single Threads post by URL, returning the post's caption, like_count, view_counts, reshare_count,… |
| [`scrapecreators/threads-search-posts`](../models/scrapecreators/threads-search-posts.md) | ~0.002 | sync | Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count,… |
| [`scrapecreators/threads-user-posts`](../models/scrapecreators/threads-user-posts.md) | ~0.002 | sync | Fetches the most recent posts from a Threads user, returning id, caption text, code, like_count, reshare_count,… |
| [`scrapecreators/tiktok-search-videos`](../models/scrapecreators/tiktok-search-videos.md) | ~0.002 | sync | Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. |
| [`scrapecreators/tiktok-user-videos`](../models/scrapecreators/tiktok-user-videos.md) | ~0.002 | sync | Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or… |
| [`scrapecreators/tiktok-video`](../models/scrapecreators/tiktok-video.md) | ~0.002 | sync | Fetches detailed data for a single TikTok video by URL, including its metadata and engagement stats. |
| [`scrapecreators/tiktok-video-comments`](../models/scrapecreators/tiktok-video-comments.md) | ~0.002 | sync | Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement. |
| [`scrapecreators/truthsocial-user-posts`](../models/scrapecreators/truthsocial-user-posts.md) | ~0.002 | sync | Fetches a paginated list of posts from a Truth Social user, returning text, id, created_at, url, content, account… |
| [`scrapecreators/x-post`](../models/scrapecreators/x-post.md) | ~0.002 | sync | Retrieves detailed information about a specific tweet by URL, including the author's profile and engagement metrics. |
| [`scrapecreators/x-user-posts`](../models/scrapecreators/x-user-posts.md) | ~0.002 | sync | Fetches tweets from a Twitter user's profile by handle. |
| [`scrapecreators/youtube-channel-videos`](../models/scrapecreators/youtube-channel-videos.md) | ~0.002 | sync | Fetches a paginated list of videos uploaded by a YouTube channel, including each video's title, URL, thumbnail, view… |
| [`scrapecreators/youtube-community-posts`](../models/scrapecreators/youtube-community-posts.md) | ~0.002 | sync | Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video,… |
| [`scrapecreators/youtube-search`](../models/scrapecreators/youtube-search.md) | ~0.002 | sync | Searches YouTube by keyword query and returns matching videos, channels, playlists, shorts, shelves, and live streams. |
| [`scrapecreators/youtube-video`](../models/scrapecreators/youtube-video.md) | ~0.002 | sync | Fetches full details for a YouTube video or short, including title, description, thumbnail, view count (views), like… |
| [`scrapecreators/youtube-video-comments`](../models/scrapecreators/youtube-video-comments.md) | ~0.002 | sync | Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count,… |
| [`sec-edgar/companies-get`](../models/sec-edgar/companies-get.md) | ~0.01 | sync | A single filer's profile or its complete filing history page by page. |
| [`sec-edgar/companies-list`](../models/sec-edgar/companies-list.md) | ~0.01 | sync | Bulk collection of every listed filer's profile. |
| [`sec-edgar/companies-status`](../models/sec-edgar/companies-status.md) | ~0.01 | sync | Before a bulk run of companies_list, or to detect that the ticker index changed. |
| [`sec-edgar/company`](../models/sec-edgar/company.md) | ~0.01 | sync | Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category,… |
| [`sec-edgar/concept`](../models/sec-edgar/concept.md) | ~0.01 | sync | Every reported value of one XBRL concept for a filer (Revenues, NetIncomeLoss, Assets, EarningsPerShareDiluted ...)… |
| [`sec-edgar/daily-index-changes`](../models/sec-edgar/daily-index-changes.md) | ~0.01 | sync | Incremental collection of new filings since a date; filter forms and 8-K items for M&A events. |
| [`sec-edgar/daily-index-get`](../models/sec-edgar/daily-index-get.md) | ~0.01 | sync | Details of one accession seen in daily_index_list or daily_index_changes. |
| [`sec-edgar/daily-index-list`](../models/sec-edgar/daily-index-list.md) | ~0.01 | sync | Collect every filing of a business day, or the day's 8-Ks with given items. |
| [`sec-edgar/daily-index-status`](../models/sec-edgar/daily-index-status.md) | ~0.01 | sync | To learn which day's index exists before daily_index_list, or to pin a publication. |
| [`sec-edgar/facts-list`](../models/sec-edgar/facts-list.md) | ~0.01 | sync | Bulk collection of a filer's financial facts. |
| [`sec-edgar/facts-status`](../models/sec-edgar/facts-status.md) | ~0.01 | sync | Before paging facts_list for a CIK, or to detect that a filer's facts changed. |
| [`sec-edgar/filing`](../models/sec-edgar/filing.md) | ~0.01 | sync | One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing… |
| [`sec-edgar/filings`](../models/sec-edgar/filings.md) | ~0.01 | sync | List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and… |
| [`sec-edgar/form-d`](../models/sec-edgar/form-d.md) | ~0.01 | sync | After form_d_search, or with an accession number from a Form D link: how much a startup or fund raised or is raising,… |
| [`sec-edgar/form-d-search`](../models/sec-edgar/form-d-search.md) | ~0.01 | sync | Private fundraising disclosed to the SEC: which startups or funds filed a Form D this week, a company's Form D history… |
| [`sec-edgar/holdings-13f`](../models/sec-edgar/holdings-13f.md) | ~0.01 | sync | Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer,… |
| [`sec-edgar/insider-transactions-get`](../models/sec-edgar/insider-transactions-get.md) | ~0.01 | sync | To read one filing's complete structured content, footnotes included, after insider_transactions_list. |
| [`sec-edgar/insider-transactions-list`](../models/sec-edgar/insider-transactions-list.md) | ~0.01 | sync | To collect every insider transaction of a quarter in order, or to dump one raw table (DERIV_TRANS, NONDERIV_HOLDING,… |
| [`sec-edgar/insider-transactions-status`](../models/sec-edgar/insider-transactions-status.md) | ~0.01 | sync | To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the… |
| [`sec-edgar/ownership-13d13g-changes`](../models/sec-edgar/ownership-13d13g-changes.md) | ~0.01 | sync | To catch up on every 13D/13G filed since a date without re-reading whole days. |
| [`sec-edgar/ownership-13d13g-get`](../models/sec-edgar/ownership-13d13g-get.md) | ~0.01 | sync | To read one filing's reporting persons and ownership figures when its accession is known. |
| [`sec-edgar/ownership-13d13g-list`](../models/sec-edgar/ownership-13d13g-list.md) | ~0.01 | sync | To collect every 13D/13G filed on a day; follow next_cursor until has_more is false. |
| [`sec-edgar/ownership-13d13g-status`](../models/sec-edgar/ownership-13d13g-status.md) | ~0.01 | sync | To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a… |
| [`sec-edgar/product-revenue`](../models/sec-edgar/product-revenue.md) | ~0.01 | sync | Reported sales of a named drug or product (Keytruda, Opdivo, Enhertu, Trikafta) by quarter, half-year or year as the… |
| [`sec-edgar/search`](../models/sec-edgar/search.md) | ~0.01 | sync | Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with… |
| [`sec-edgar/sections`](../models/sec-edgar/sections.md) | ~0.01 | sync | Item sections of a 10-K or 10-Q as plain text: Item 1 Business, 1A Risk Factors, 7 MD&A, 8 Financial Statements and so… |
| [`sec/filings`](../models/sec/filings.md) | ~0.00132 | sync | List a public company's SEC EDGAR filings - form type, filing date, accession number, and document links - by ticker,… |
| [`secform4/13d-filings`](../models/secform4/13d-filings.md) | 0.01 / call | async | Returns recent Schedule 13D filings showing significant ownership positions (>5%) in public companies. 13D filers are… |
| [`secform4/13g-filings`](../models/secform4/13g-filings.md) | 0.01 / call | async | Returns recent Schedule 13G filings showing passive ownership positions (>5%) in public companies. 13G filers are… |
| [`secform4/company-insider-trading`](../models/secform4/company-insider-trading.md) | 0.01 / call | async | Returns the full insider trading history for a specific company identified by its SEC CIK number. Includes all buy,… |
| [`secform4/insider-buy-sell-ratios`](../models/secform4/insider-buy-sell-ratios.md) | 0.01 / call | async | Returns aggregate insider buy/sell ratio data with daily data points going back to 2003. Includes buy count, sell… |
| [`secform4/insider-buys`](../models/secform4/insider-buys.md) | 0.01 / call | async | Returns recent insider purchase transactions from SEC Form 4 filings. Data is delayed by 6 months for public users. |
| [`secform4/insider-sales`](../models/secform4/insider-sales.md) | 0.01 / call | async | Returns recent insider sale transactions from SEC Form 4 filings. Each transaction includes company info, insider… |
| [`secform4/search`](../models/secform4/search.md) | 0.01 / call | async | Searches for insider trading activity by company ticker symbol, CIK number, or company name. Returns all matching… |
| [`secform4/significant-insider-buys`](../models/secform4/significant-insider-buys.md) | 0.01 / call | async | Returns insider purchase transactions filtered to significant buys only (larger dollar amounts). Same fields as… |
| [`secform4/stock-options`](../models/secform4/stock-options.md) | 0.01 / call | async | Returns recent stock option transactions including exercises, awards, grants, conversions, and tax withholdings from… |
| [`seek/company`](../models/seek/company.md) | example: 0.001 | sync | Look up an employer profile on SEEK using a company identifier or page URL to retrieve company size, industry, review… |
| [`seek/company-jobs`](../models/seek/company-jobs.md) | example: 0.00575 | sync | List active job openings for a specific employer on SEEK using their numeric advertiser ID. Retrieve position details,… |
| [`seek/company-reviews`](../models/seek/company-reviews.md) | example: 0.013437 | sync | List employee reviews, overall ratings, pros, and cons for an employer using its SEEK profile identifier or company URL. |
| [`seek/job-detail`](../models/seek/job-detail.md) | example: 0.001 | sync | Look up detailed information for a single job posting on SEEK, Jobstreet, or JobsDB using its URL or job ID. |
| [`seek/search`](../models/seek/search.md) | examples: 0.002084–0.02084 | sync | Search job listings across supported SEEK regional markets using keywords and location filters. Returns posting… |
| [`segari/scrape/product`](../models/segari/scrape/product.md) | 0.024 / call | async | Extract structured data from a Segari product page URL: price, availability and product details. |
| [`semrush/backlink-anchors`](../models/semrush/backlink-anchors.md) | ~0.08 | sync | Anchor texts used in backlinks to a domain or URL, with backlink counts per anchor. |
| [`semrush/backlink-competitors`](../models/semrush/backlink-competitors.md) | ~0.08 | sync | Domains with a backlink profile similar to the target, ranked by similarity. |
| [`semrush/backlinks`](../models/semrush/backlinks.md) | ~0.08 | sync | Backlinks pointing to a domain or URL, with source URL, target URL and anchor text. |
| [`semrush/backlinks-overview`](../models/semrush/backlinks-overview.md) | 0.004 / call | sync | Backlink summary for a domain or URL: Authority Score, total backlinks, referring domains, URLs and IPs. |
| [`semrush/broad-match-keywords`](../models/semrush/broad-match-keywords.md) | ~0.04 | sync | Broad-match keyword ideas for a seed phrase with search volume, CPC and competition, from a regional database. |
| [`semrush/domain-organic-competitors`](../models/semrush/domain-organic-competitors.md) | ~0.08 | sync | Domains competing with the target in Google organic results, with relevance and common keywords. |
| [`semrush/domain-organic-keywords`](../models/semrush/domain-organic-keywords.md) | ~0.02 | sync | Keywords a domain ranks for in Google organic search, with position, search volume, CPC and URL. |
| [`semrush/domain-overview`](../models/semrush/domain-overview.md) | 0.001 / call (free quota) | sync | Semrush rank, organic keywords, organic traffic, traffic cost and paid keywords for a domain. |
| [`semrush/domain-paid-keywords`](../models/semrush/domain-paid-keywords.md) | ~0.04 | sync | Keywords a domain bids on in Google Ads, with ad position, search volume, CPC and landing URL. |
| [`semrush/domain-rank-history`](../models/semrush/domain-rank-history.md) | ~0.02 | sync | Monthly history of a domain's Semrush rank, organic keywords, organic traffic and traffic cost. |
| [`semrush/domain-vs-domain`](../models/semrush/domain-vs-domain.md) | ~0.16 | sync | Keyword gap between domains: shared and unique keywords with each domain's ranking position. |
| [`semrush/indexed-pages`](../models/semrush/indexed-pages.md) | ~0.08 | sync | Pages of a domain that receive backlinks, with the backlink count of each page. |
| [`semrush/keyword-difficulty`](../models/semrush/keyword-difficulty.md) | ~0.005 | sync | Keyword difficulty score (0-100) for a phrase in a regional Semrush database. |
| [`semrush/keyword-organic-results`](../models/semrush/keyword-organic-results.md) | ~0.02 | sync | Domains and URLs ranking in Google organic results for a keyword, by position. |
| [`semrush/keyword-overview`](../models/semrush/keyword-overview.md) | 0.001 / call (free quota) | sync | Search volume, CPC, competition and number of results for a keyword in a regional database. |
| [`semrush/keyword-paid-results`](../models/semrush/keyword-paid-results.md) | ~0.04 | sync | Advertisers bidding on a keyword in Google Ads, with ad position and landing URL. |
| [`semrush/question-keywords`](../models/semrush/question-keywords.md) | ~0.08 | sync | Question-form keyword ideas for a seed phrase, with search volume, CPC and competition. |
| [`semrush/referring-domains`](../models/semrush/referring-domains.md) | ~0.08 | sync | Domains linking to the target, with the number of backlinks from each domain. |
| [`semrush/url-organic-keywords`](../models/semrush/url-organic-keywords.md) | ~0.02 | sync | Keywords a single URL ranks for in Google organic search, with position, search volume and CPC. |
| [`shein/product`](../models/shein/product.md) | ~0.0048 | sync | Look up comprehensive product details for a SHEIN US catalog item using its product ID. Get pricing, stock counts,… |
| [`shein/search`](../models/shein/search.md) | ~0.0048 | sync | Search the SHEIN US catalog by keyword to retrieve product listings with prices, stock status, ratings, and image links. |
| [`shop-app/categories`](../models/shop-app/categories.md) | 0.03 / call | sync | Returns all top-level shopping categories available on shop.app. Categories include a Shopify GID, display name, and… |
| [`shop-app/homepage-featured-products`](../models/shop-app/homepage-featured-products.md) | 0.03 / call | sync | Retrieves featured products from the shop.app homepage feed (the product shelves shown to an anonymous visitor, such… |
| [`shop-app/merchant-info`](../models/shop-app/merchant-info.md) | 0.03 / call | sync | Retrieves merchant profile information including name, website, reviews, contacts, store sections, and visual theme.… |

Page 21 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-20.md) · [Next page](api-22.md)
