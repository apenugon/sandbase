# SandBase data APIs · `youtube/web-v2/related-videos` to `zoopla/search-sold-house-prices`

Page 25 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-24.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`youtube/web-v2/related-videos`](../models/youtube/web-v2/related-videos.md) | 0.001 / call | sync | Returns a list of related videos for a given YouTube video by ID or URL. Includes an option to format the returned… |
| [`youtube/web-v2/search-channels`](../models/youtube/web-v2/search-channels.md) | 0.001 / call (free quota) | sync | Searches YouTube channels by query terms and returns channel listings. Supports paginated results using continuation… |
| [`youtube/web-v2/search-suggestions`](../models/youtube/web-v2/search-suggestions.md) | 0.001 / call (free quota) | sync | Returns YouTube autocomplete search suggestions for a given keyword query. Supports optional geographic region and… |
| [`youtube/web-v2/shorts-search`](../models/youtube/web-v2/shorts-search.md) | 0.001 / call | sync | YouTube Shorts specialized search using native YouTube API. |
| [`youtube/web-v2/shorts-search-v2`](../models/youtube/web-v2/shorts-search-v2.md) | 0.002 / call (free quota) | sync | Searches for YouTube Shorts matching a query keyword. Results can be filtered by upload date and sorted by relevance,… |
| [`youtube/web-v2/signed-stream-url`](../models/youtube/web-v2/signed-stream-url.md) | 0.001 / call (free quota) | sync | Returns a signed playback stream URL for a specific YouTube video format. Requires a format itag identifier alongside… |
| [`youtube/web-v2/video-captions`](../models/youtube/web-v2/video-captions.md) | 0.008 / call | sync | Returns available video caption tracks or transcripts in multiple formats, filtered by video identifier and language… |
| [`youtube/web-v2/video-captions-result`](../models/youtube/web-v2/video-captions-result.md) | 0.0015 / call | sync | Returns the status and finished captions for an asynchronous video caption request by job ID. Supports output formats… |
| [`youtube/web-v2/video-comment-replies`](../models/youtube/web-v2/video-comment-replies.md) | 0.001 / call | sync | Returns second-level replies for a YouTube video comment using a continuation token, with optional filters for region,… |
| [`youtube/web-v2/video-comments`](../models/youtube/web-v2/video-comments.md) | 0.001 / call | sync | Retrieves top-level comments for a YouTube video specified by video ID. Supports sorting by top or newest, regional… |
| [`youtube/web-v2/video-info`](../models/youtube/web-v2/video-info.md) | 0.001 / call (free quota) | sync | Returns detailed video information and caption tracks for a specified YouTube video ID. Supports optional parameters… |
| [`youtube/web-v2/video-info-v2`](../models/youtube/web-v2/video-info-v2.md) | 0.001 / call (free quota) | sync | Returns comprehensive details for a YouTube video identified by its ID or direct URL, with an option to retrieve a… |
| [`youtube/web-v2/video-streams`](../models/youtube/web-v2/video-streams.md) | 0.001 / call (free quota) | sync | Returns stream details and media information for a specified YouTube video. Queries accept either a direct video… |
| [`youtube/web-v2/video-streams-v2`](../models/youtube/web-v2/video-streams-v2.md) | 0.004 / call | sync | Retrieves stream information and playback details for a YouTube video. Queries data using either a video ID or a full… |
| [`youtube/web/channel-id`](../models/youtube/web/channel-id.md) | 0.001 / call | sync | Retrieves the unique YouTube channel ID associated with a specific channel name. Provide the target channel name to… |
| [`youtube/web/channel-id-v2`](../models/youtube/web/channel-id-v2.md) | 0.001 / call | sync | Resolves a YouTube channel URL into its unique channel ID and standardized channel URL. Accepts various URL formats… |
| [`youtube/web/channel-info`](../models/youtube/web/channel-info.md) | 0.001 / call (free quota) | sync | Returns profile details and external links for a specified YouTube channel. Look up channel data using a channel… |
| [`youtube/web/channel-short-videos`](../models/youtube/web/channel-short-videos.md) | 0.001 / call | sync | Returns a list of YouTube Shorts from a specified channel. Supports pagination through an optional continuation token… |
| [`youtube/web/channel-url`](../models/youtube/web/channel-url.md) | 0.001 / call | sync | Returns the standard channel URL and vanity handle URL for a specified YouTube channel. Takes a unique channel ID as… |
| [`youtube/web/relate-video`](../models/youtube/web/relate-video.md) | 0.001 / call | sync | Returns a list of related videos for a given YouTube video ID. Supports pagination using a continuation token to… |
| [`youtube/web/search-channel`](../models/youtube/web/search-channel.md) | 0.001 / call | sync | Searches videos within a specific YouTube channel using a keyword query. Returns matching video details including… |
| [`youtube/web/search-video`](../models/youtube/web/search-video.md) | 0.001 / call (free quota) | sync | Search YouTube videos by keyword and get video ID, title, channel, views, length and publish time, with country,… |
| [`zhihu/answer-list`](../models/zhihu/answer-list.md) | 0.014286 / call | sync | Get answers for a Zhihu question with sorting and pagination controls. Use it to browse responses to a known question… |
| [`zhihu/search`](../models/zhihu/search.md) | 0.028571 / call | sync | Search Zhihu by keyword with optional result-type, sort, time-interval, topic-display, and offset controls. Use it to… |
| [`zhihu/user-articles`](../models/zhihu/user-articles.md) | 0.014286 / call | sync | Get articles published by a Zhihu user with offset pagination and publish-time or upvote sorting. Use it to browse a… |
| [`zhihu/user-follow-collections`](../models/zhihu/user-follow-collections.md) | 0.014286 / call | sync | Get Zhihu collections followed by a user, with offset pagination. Use it to browse the collections associated with a… |
| [`zhihu/user-follow-columns`](../models/zhihu/user-follow-columns.md) | 0.014286 / call | sync | Get Zhihu columns followed by a user, with offset pagination. Use it to browse the columns associated with a known… |
| [`zhihu/user-follow-topics`](../models/zhihu/user-follow-topics.md) | 0.014286 / call | sync | Get Zhihu topics followed by a user, with offset pagination. Use it to browse the topics associated with a known… |
| [`zhihu/user-followees`](../models/zhihu/user-followees.md) | 0.014286 / call | sync | Get accounts followed by a Zhihu user, with offset pagination. Use it to explore the outgoing connections of a known… |
| [`zhihu/user-followers`](../models/zhihu/user-followers.md) | 0.014286 / call | sync | Get accounts that follow a Zhihu user, with offset pagination. Use it to explore the audience connections of a known… |
| [`zhihu/user-included-articles`](../models/zhihu/user-included-articles.md) | 0.014286 / call | sync | Get the included-article records exposed for a Zhihu user, with offset pagination. Use it to browse that account's… |
| [`zhihu/user-info`](../models/zhihu/user-info.md) | 0.014286 / call | sync | Get the public profile for a Zhihu user identified by URL token. Use it to inspect an account found through Zhihu… |
| [`zhihu/web/ai-search-stream`](../models/zhihu/web/ai-search-stream.md) | 0.005 / call | sync | Returns streaming AI search results from Zhihu based on a query prompt. Supports conversational multi-turn sessions… |
| [`zhihu/web/answer-detail`](../models/zhihu/web/answer-detail.md) | 0.001 / call (free quota) | sync | Retrieves detailed information for a specific Zhihu answer using its numeric ID, including answer text, timestamps,… |
| [`zhihu/web/article-search-v3`](../models/zhihu/web/article-search-v3.md) | 0.001 / call (free quota) | sync | Search Zhihu articles and answers by keyword and get titles, excerpts, authors, vote and comment counts, with sorting,… |
| [`zhihu/web/column-article-detail`](../models/zhihu/web/column-article-detail.md) | 0.001 / call (free quota) | sync | Returns detailed information and metadata for a specific Zhihu column article, including author profile details, using… |
| [`zhihu/web/column-articles`](../models/zhihu/web/column-articles.md) | 0.001 / call (free quota) | sync | Returns articles from a specific Zhihu column, including titles, content snippets, vote counts, and author profile… |
| [`zhihu/web/column-comment-config`](../models/zhihu/web/column-comment-config.md) | 0.001 / call | sync | Returns comment settings and options for a Zhihu column article based on the provided article identifier. |
| [`zhihu/web/column-recommend`](../models/zhihu/web/column-recommend.md) | 0.001 / call | sync | Returns recommended similar columns and articles for a specified Zhihu article ID, with support for pagination limits… |
| [`zhihu/web/column-relationship`](../models/zhihu/web/column-relationship.md) | 0.001 / call | sync | Returns interaction details and relationship metadata for a Zhihu column article, including endorsement reaction text… |
| [`zhihu/web/column-search-v3`](../models/zhihu/web/column-search-v3.md) | 0.001 / call | sync | Searches Zhihu columns matching a specified query term. Returns matching column profiles, follower counts, article… |
| [`zhihu/web/comment-v5`](../models/zhihu/web/comment-v5.md) | 0.001 / call | sync | Get the comments on a Zhihu answer: comment text, author, time, like and reply counts, with sorting and pagination. |
| [`zhihu/web/ebook-search-v3`](../models/zhihu/web/ebook-search-v3.md) | 0.001 / call | sync | Searches Zhihu for ebooks matching a query term. Returns publication details including commodity IDs, SKU IDs, and… |
| [`zhihu/web/hot-list`](../models/zhihu/web/hot-list.md) | 0.001 / call (free quota) | sync | Get the Zhihu hot list: trending questions with title, excerpt, heat, answer and follower counts, and links. |
| [`zhihu/web/hot-recommend`](../models/zhihu/web/hot-recommend.md) | 0.001 / call | sync | Returns hot recommendation items and content snippets from Zhihu Web. Supports pagination through offset and… |
| [`zhihu/web/pin-comments`](../models/zhihu/web/pin-comments.md) | 0.001 / call | sync | Returns comments for a Zhihu pin, including author details, like counts, and reply counts. Supports sorting by score… |
| [`zhihu/web/pin-detail`](../models/zhihu/web/pin-detail.md) | 0.001 / call | sync | Retrieves the full content and details of a single Zhihu pin using its unique pin identifier. Returns parsed text… |
| [`zhihu/web/preset-search`](../models/zhihu/web/preset-search.md) | 0.001 / call | sync | Retrieves preset search recommendations and default placeholder queries from Zhihu Web. Returns trending search terms… |
| [`zhihu/web/question-answers`](../models/zhihu/web/question-answers.md) | 0.001 / call (free quota) | sync | Returns a list of answers for a specified Zhihu question. Supports pagination through cursor or offset parameters and… |
| [`zhihu/web/question-detail`](../models/zhihu/web/question-detail.md) | 0.001 / call (free quota) | sync | Retrieves question information on Zhihu using a question ID. Returns the question title, answer counts, comment… |
| [`zhihu/web/recommend-followees`](../models/zhihu/web/recommend-followees.md) | 0.001 / call | sync | Returns a list of recommended users to follow on Zhihu. Access personalized author and contributor suggestions… |
| [`zhihu/web/salt-search-v3`](../models/zhihu/web/salt-search-v3.md) | 0.001 / call (free quota) | sync | Returns Zhihu Salt column and chapter search results matching a specified keyword. Supports pagination with offset and… |
| [`zhihu/web/scholar-search-v3`](../models/zhihu/web/scholar-search-v3.md) | 0.001 / call | sync | Search Zhihu Scholar papers matching specified keywords and filters. Returns paper details including IDs, titles,… |
| [`zhihu/web/search-recommend`](../models/zhihu/web/search-recommend.md) | 0.001 / call | sync | Returns recommended search queries and trending suggestions from Zhihu Web. Helps discover popular topics and keywords… |
| [`zhihu/web/search-suggest`](../models/zhihu/web/search-suggest.md) | 0.001 / call (free quota) | sync | Returns search query suggestions and related topics from Zhihu based on a specified search keyword. |
| [`zhihu/web/sub-comment-v5`](../models/zhihu/web/sub-comment-v5.md) | 0.001 / call | sync | Returns replies to a specific Zhihu comment. Supports pagination through limit and offset parameters alongside custom… |
| [`zhihu/web/topic-search-v3`](../models/zhihu/web/topic-search-v3.md) | 0.001 / call (free quota) | sync | Searches Zhihu topics by keyword and returns matching topic profiles, follower metrics, and highlighted text matches… |
| [`zhihu/web/user-answers`](../models/zhihu/web/user-answers.md) | 0.001 / call (free quota) | sync | Returns answers posted by a specific Zhihu user based on their user token. Supports pagination and sorting results by… |
| [`zhihu/web/user-articles`](../models/zhihu/web/user-articles.md) | 0.001 / call | sync | Retrieves articles posted by a specific Zhihu author using their user identifier. Supports sorting by post date or… |
| [`zhihu/web/user-collections`](../models/zhihu/web/user-collections.md) | 0.001 / call | sync | Returns collections curated by a specific Zhihu user using their user URL token. Supports pagination controls via… |
| [`zhihu/web/user-follow-collections`](../models/zhihu/web/user-follow-collections.md) | 0.001 / call | sync | Returns collections followed by a specific Zhihu user using their account identifier. Supports pagination to browse… |
| [`zhihu/web/user-follow-columns`](../models/zhihu/web/user-follow-columns.md) | 0.001 / call | sync | Returns the list of columns followed by a specific Zhihu user. Supports pagination controls via limit and offset… |
| [`zhihu/web/user-follow-questions`](../models/zhihu/web/user-follow-questions.md) | 0.001 / call | sync | Returns a list of questions followed by a specified Zhihu user. Supports pagination controls through page size and… |
| [`zhihu/web/user-follow-topics`](../models/zhihu/web/user-follow-topics.md) | 0.001 / call (free quota) | sync | Returns the list of topics followed by a specific Zhihu user. Filter and paginate results using user token, limit, and… |
| [`zhihu/web/user-followees`](../models/zhihu/web/user-followees.md) | 0.001 / call | sync | Returns the list of accounts that a specific Zhihu user follows. Supports pagination through limit and offset… |
| [`zhihu/web/user-followers`](../models/zhihu/web/user-followers.md) | 0.001 / call | sync | Retrieves a paginated list of followers for a specified Zhihu user profile. Supports offset and limit parameters for… |
| [`zhihu/web/user-included-articles`](../models/zhihu/web/user-included-articles.md) | 0.001 / call | sync | Returns articles included or featured by a specific Zhihu user. Filter results using pagination parameters alongside… |
| [`zhihu/web/user-info`](../models/zhihu/web/user-info.md) | 0.001 / call | sync | Retrieves public profile metrics and details for a Zhihu user. Returns article counts, answer counts, follower totals,… |
| [`zhihu/web/user-pins`](../models/zhihu/web/user-pins.md) | 0.001 / call | sync | Returns a list of pins or moments posted by a specific Zhihu user. Supports pagination controls using offset and limit… |
| [`zhihu/web/user-search-v3`](../models/zhihu/web/user-search-v3.md) | 0.001 / call (free quota) | sync | Search for Zhihu user profiles by query terms. Returns matching accounts along with follower numbers, article counts,… |
| [`zhihu/web/user-segments`](../models/zhihu/web/user-segments.md) | 0.001 / call | sync | Returns highlighted text segments and line comments for a specified Zhihu member. Supports filtering by content type… |
| [`zhihu/web/video-list`](../models/zhihu/web/video-list.md) | 0.001 / call | sync | Retrieves a paginated list of videos from the Zhihu web platform. Supports pagination controls through page size and… |
| [`zhihu/web/video-search-v3`](../models/zhihu/web/video-search-v3.md) | 0.001 / call | sync | Returns Zhihu video search results matching a specified keyword. Supports pagination using offset and limit… |
| [`zhuanzhuan/bestsellers`](../models/zhuanzhuan/bestsellers.md) | 0.045 | sync | Retrieve the top-selling product models over the trailing 30 days across categories on Zhuanzhuan, along with sub-rank… |
| [`zhuanzhuan/categories`](../models/zhuanzhuan/categories.md) | 0.0045 | sync | List categories, brands, or device models across the Zhuanzhuan catalog based on the selected hierarchy level. |
| [`zhuanzhuan/gold-price`](../models/zhuanzhuan/gold-price.md) | 0.025001 | sync | Get the current gold trade-in valuation and approximately 30 days of daily historical rates from Zhuanzhuan. This… |
| [`zhuanzhuan/item-detail`](../models/zhuanzhuan/item-detail.md) | 0.025001 | sync | Look up complete product specifications, pricing, seller statistics, and quality inspection reports for a Zhuanzhuan… |
| [`zhuanzhuan/market-price`](../models/zhuanzhuan/market-price.md) | 0.025001 | sync | Look up second-hand market valuations, active listing ranges, and weekly pricing trends for a specific product model ID. |
| [`zhuanzhuan/model-deals`](../models/zhuanzhuan/model-deals.md) | 0.045 | sync | List recent completed buyer transactions for a specific device model using its model identifier. Returns transaction… |
| [`zhuanzhuan/model-reviews`](../models/zhuanzhuan/model-reviews.md) | 0.025001 | sync | Get buyer reviews and satisfaction ratings for a specific product model on Zhuanzhuan by model ID. |
| [`zhuanzhuan/new-arrivals`](../models/zhuanzhuan/new-arrivals.md) | 0.045 | sync | List newly listed secondhand merchandise across Zhuanzhuan or within a specific category, returning item details,… |
| [`zhuanzhuan/product-offers`](../models/zhuanzhuan/product-offers.md) | 0.045 | sync | Look up and compare active listings of the same model on Zhuanzhuan using an item identifier or link. Returns up to… |
| [`zhuanzhuan/qc-records`](../models/zhuanzhuan/qc-records.md) | 0.045 | sync | List recent quality check records and inspection outcomes for a specific device model using its model ID. |
| [`zhuanzhuan/recycle-deals`](../models/zhuanzhuan/recycle-deals.md) | 0.045 | sync | List recent trade-in transactions and seller reviews across Zhuanzhuan using pagination tokens. |
| [`zhuanzhuan/recycle-market`](../models/zhuanzhuan/recycle-market.md) | 0.045 | sync | List trade-in market valuations and demand metrics for device models ordered by popularity. Filter listings by… |
| [`zhuanzhuan/recycle-models`](../models/zhuanzhuan/recycle-models.md) | 0.045 | sync | Search Zhuanzhuan's trade-in device catalog by keyword to retrieve matching device models, identifiers, and maximum… |
| [`zhuanzhuan/recycle-price-table`](../models/zhuanzhuan/recycle-price-table.md) | 0.045 | sync | List trade-in valuation records for device models within a Zhuanzhuan product category. Filter by category ID or brand… |
| [`zhuanzhuan/recycle-quote`](../models/zhuanzhuan/recycle-quote.md) | 0.025001 | sync | Look up trade-in valuation, price trends, configuration options, and recent completed transactions for a specific… |
| [`zhuanzhuan/recycle-rankings`](../models/zhuanzhuan/recycle-rankings.md) | 0.045 | sync | List popular trade-in device models and price-reducing defect rankings on Zhuanzhuan by board category. |
| [`zhuanzhuan/reviews`](../models/zhuanzhuan/reviews.md) | 0.045 | sync | List buyer reviews for a specific Zhuanzhuan item listing using an item URL or ID. Includes review text, ratings,… |
| [`zhuanzhuan/search`](../models/zhuanzhuan/search.md) | 0.045 | sync | Search Zhuanzhuan's officially inspected listings by keyword, category, price range, and item condition. |
| [`zhuanzhuan/seller-info`](../models/zhuanzhuan/seller-info.md) | 0.009 | sync | Look up public profile metrics and account metadata for a Zhuanzhuan seller using a numeric seller ID or profile URL.… |
| [`zhuanzhuan/seller-items`](../models/zhuanzhuan/seller-items.md) | 0.045 | sync | List inspected items currently listed for sale by a specific Zhuanzhuan seller. Accepts a seller ID or profile URL… |
| [`zhuanzhuan/trending-searches`](../models/zhuanzhuan/trending-searches.md) | 0.0045 | sync | List ranked search box keywords and suggested terms for a specific Zhuanzhuan category. |
| [`zillow/agent-profile`](../models/zillow/agent-profile.md) | 0.0008 / call (free quota) | sync | Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and… |
| [`zillow/mortgage-rates`](../models/zillow/mortgage-rates.md) | 0.05 / call | async | Retrieve current mortgage interest rates from Zillow Home Loans. Returns rates for various loan types including… |
| [`zillow/open-houses`](../models/zillow/open-houses.md) | 0.03 / call | async | Retrieve the scheduled open houses for a property listing by its Zillow property ID (zpid), together with the… |
| [`zillow/property-details`](../models/zillow/property-details.md) | 0.0008 / call (free quota) | sync | Fetch full details for a single Zillow property listing by URL (price, facts and features, photos, and price/tax… |
| [`zillow/search`](../models/zillow/search.md) | 0.01 / call | sync | Search Zillow listings by region or map bounds with status, price, beds, baths, home type and size filters, returning… |
| [`zillow/zestimate`](../models/zillow/zestimate.md) | ~0.0008 | sync | Get a home's Zestimate and rent Zestimate from Zillow by its listing URL, along with price, facts and features,… |
| [`ziprecruiter/company-jobs`](../models/ziprecruiter/company-jobs.md) | ~0.01 | sync | After search_jobs, with the company slug from a card's company_url (e.g. |
| [`ziprecruiter/job`](../models/ziprecruiter/job.md) | ~0.01 | sync | After search_jobs or company_jobs, with a card's url. |
| [`ziprecruiter/salary`](../models/ziprecruiter/salary.md) | ~0.01 | sync | salary benchmark for a title and city; not a posting's salary (that is on the job card). |
| [`ziprecruiter/search-jobs`](../models/ziprecruiter/search-jobs.md) | ~0.01 | sync | Start here to find job detail URLs and company slugs; pass page=next_page to continue. |
| [`ziprecruiter/suggest-locations`](../models/ziprecruiter/suggest-locations.md) | ~0.01 | sync | Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. |
| [`ziprecruiter/suggest-titles`](../models/ziprecruiter/suggest-titles.md) | ~0.01 | sync | Normalize free text into a title ZipRecruiter knows before search_jobs or salary. |
| [`zoopla/property-listing-details`](../models/zoopla/property-listing-details.md) | 0.09 / call | sync | Get full details of a specific property listing by its Zoopla listing ID. Tries for-sale first, then to-rent if not… |
| [`zoopla/search-estate-agents`](../models/zoopla/search-estate-agents.md) | 0.03 / call | sync | Search for estate agents in a specific location. Returns a paginated list of agents with contact details, logo,… |
| [`zoopla/search-properties-for-sale`](../models/zoopla/search-properties-for-sale.md) | 0.09 / call | sync | Search properties for sale in a specific UK location. |
| [`zoopla/search-properties-to-rent`](../models/zoopla/search-properties-to-rent.md) | 0.03 / call | sync | Search properties to rent in a specific UK location. Returns paginated results including featured and regular rental… |
| [`zoopla/search-sold-house-prices`](../models/zoopla/search-sold-house-prices.md) | 0.06 / call | sync | Search sold house prices in a specific area. Returns paginated results with property sale history including last sale… |

Page 25 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-24.md)
