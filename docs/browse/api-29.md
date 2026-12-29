# SandBase data APIs · `yahoo/trends` to `zhuanzhuan/market-price`

Page 29 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-28.md) · [Next page](api-30.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`yahoo/trends`](../models/yahoo/trends.md) | 0.01 / call | sync | List trending searches on Yahoo right now, with topic, related links and videos. |
| [`yahoo/videos`](../models/yahoo/videos.md) | 0.015 / call | sync | Yahoo Videos results for a keyword: titles, thumbnails, durations and source sites. |
| [`yandex/images`](../models/yandex/images.md) | 0.015 / call | sync | Yandex Images results for a keyword: image URLs, thumbnails, sizes and source pages. |
| [`yandex/market`](../models/yandex/market.md) | examples: 0.033584–0.16792 | sync | Search e-commerce product listings on Yandex Market using keywords, price thresholds, and location parameters. Returns… |
| [`yandex/reviews`](../models/yandex/reviews.md) | examples: 0.002084–0.02084 | sync | List customer reviews, star ratings, and author details for locations on Yandex Maps using a place URL or business ID. |
| [`yandex/search`](../models/yandex/search.md) | 0.01 / call | sync | Get Yandex web results for a query with organic results and pagination, localized by Yandex domain, region and language. |
| [`yandex/videos`](../models/yandex/videos.md) | 0.015 / call | sync | Yandex Videos results for a keyword: titles, thumbnails, durations and source sites. |
| [`ycombinator/company`](../models/ycombinator/company.md) | 0.01 / call | async | Retrieve full details for a YC company by its slug. Returns comprehensive company profile including founders with… |
| [`ycombinator/partners`](../models/ycombinator/partners.md) | 0.01 / call | async | List all current YC Partners. Returns partner profiles with name, slug, title, short bio, and photo URLs. |
| [`ycombinator/person-detail`](../models/ycombinator/person-detail.md) | 0.01 / call | async | Get a detailed profile for a YC partner by slug. Returns full biography, achievement stats, associated companies, blog… |
| [`ycombinator/search-companies`](../models/ycombinator/search-companies.md) | 0.01 / call | async | Search and filter the YC company directory via Algolia. Returns paginated results with company metadata including… |
| [`ycombinator/search-founders`](../models/ycombinator/search-founders.md) | 0.01 / call | async | Search the YC founder directory via Algolia. Returns paginated results with founder metadata including name, current… |
| [`ycombinator/search-jobs`](../models/ycombinator/search-jobs.md) | 0.01 / call | async | List job openings at YC companies from workatastartup.com, filtered by role category. Returns up to 30 jobs per call… |
| [`yellowpages/business-details`](../models/yellowpages/business-details.md) | 0.03 / call | sync | Fetch comprehensive details for a specific business by its YellowPages URL path. Returns name, contact info, hours of… |
| [`yellowpages/business-reviews`](../models/yellowpages/business-reviews.md) | 0.03 / call | sync | Retrieve customer reviews for a business from its YellowPages detail page. Returns review author, date, star rating,… |
| [`yellowpages/category-list`](../models/yellowpages/category-list.md) | 0.03 / call | sync | List business categories from the YellowPages categories page, organized by service group (e.g., Home Services,… |
| [`yellowpages/check-pos-technology`](../models/yellowpages/check-pos-technology.md) | 0.03 / call | sync | Check a business website for POS (Point of Sale) technology signals by scanning the page HTML for mentions of specific… |
| [`yellowpages/explore-cities`](../models/yellowpages/explore-cities.md) | 0.03 / call | sync | Return a list of all US states from the YellowPages sitemap for browsing businesses by location. Each state entry… |
| [`yellowpages/search-businesses`](../models/yellowpages/search-businesses.md) | 0.03 / call | sync | Full-text search for businesses by keyword and location on YellowPages.com. |
| [`yellowpages/search-filters`](../models/yellowpages/search-filters.md) | 0.03 / call | sync | Get available search filters for a query and location. Returns quick filter options (e.g., 'OPEN 24 Hours') and nearby… |
| [`yelp/place`](../models/yelp/place.md) | 0.01 / call | sync | Get a Yelp business by place ID or alias with rating, review count, categories, hours, address, phone, website,… |
| [`yelp/reviews`](../models/yelp/reviews.md) | 0.00015 / call | sync | Public reviews of a Yelp business by place ID: rating, text, date and reviewer, with paging and sorting. |
| [`yelp/search`](../models/yelp/search.md) | 0.00015 / call (free quota) | sync | Search Yelp businesses by keyword and location: name, rating, review count, price level, categories and address. |
| [`youku/channel-feed`](../models/youku/channel-feed.md) | example: 0.096 | sync | List titles from a selected Youku channel category along with ranking positions, summaries, and artwork links. |
| [`youku/episodes`](../models/youku/episodes.md) | example: 0.036 | sync | Search for episodes of a show on Youku using a title keyword and retrieve episode titles, durations, and playback URLs. |
| [`youku/search-suggest`](../models/youku/search-suggest.md) | example: 0.0045 | sync | Get autocomplete search queries suggested by Youku for a specific keyword. |
| [`youku/search-video`](../models/youku/search-video.md) | 0.014286 / call | sync | Search Youku videos by keyword with page-based pagination. Use it to discover videos related to a topic, title,… |
| [`youku/user-detail`](../models/youku/user-detail.md) | 0.014286 / call | sync | Get a Youku user profile identified by UID. Use it to look up a known account for creator research, profile review, or… |
| [`youku/video-detail`](../models/youku/video-detail.md) | 0.014286 / call | sync | Get details for a Youku video identified by video ID. Use it to look up a known video for content review, cataloging,… |
| [`youtube/channel`](../models/youtube/channel.md) | ~0.00045 | sync | Fetch a YouTube channel's stats (subscribers, video count, total views, description) and the links on its About page,… |
| [`youtube/channel-community-posts`](../models/youtube/channel-community-posts.md) | ~0.0012 | sync | List a YouTube channel's community posts by handle or channel ID with cursor pagination (text, likes, image, publish… |
| [`youtube/channel-lives`](../models/youtube/channel-lives.md) | ~0.0012 | sync | List a YouTube channel's live and past-live streams by handle or channel ID with cursor pagination (title, views,… |
| [`youtube/channel-playlists`](../models/youtube/channel-playlists.md) | ~0.0012 | sync | List a YouTube channel's playlists by handle or channel ID with cursor pagination (title, video count, thumbnail). |
| [`youtube/channel-shorts`](../models/youtube/channel-shorts.md) | 0.014286 / call | sync | Get public Shorts from a YouTube channel ID with optional continuation-token pagination. Use it to browse a channel's… |
| [`youtube/channel-videos`](../models/youtube/channel-videos.md) | 0.014286 / call | sync | Get public videos from a YouTube channel, with optional cursor-based pagination. Use it to browse a channel's uploads… |
| [`youtube/comment-replies`](../models/youtube/comment-replies.md) | ~0.0012 | sync | List replies to a YouTube comment using a continuation token with cursor pagination (text, author, likes, publish time). |
| [`youtube/community-post`](../models/youtube/community-post.md) | ~0.0012 | sync | Fetch a single YouTube community post by URL (text, images, channel, publish time). |
| [`youtube/followers`](../models/youtube/followers.md) | example: 0.001 | sync | Look up aggregate subscriber numbers and profile identifiers for a YouTube channel by handle, channel ID, or channel… |
| [`youtube/game-lives`](../models/youtube/game-lives.md) | example: 0.045 | sync | List active live broadcasts for a specific video game on YouTube using its channel identifier. Filter streams by… |
| [`youtube/music-charts`](../models/youtube/music-charts.md) | example: 0.045 | sync | List official YouTube Music chart playlists by country code. Retrieve curated playlists for top tracks, music videos,… |
| [`youtube/music-new-releases`](../models/youtube/music-new-releases.md) | example: 0.045 | sync | List recent music albums, singles, and curated playlists from YouTube Music with an optional result limit. |
| [`youtube/playlist`](../models/youtube/playlist.md) | ~0.0012 | sync | List every video in a YouTube playlist (title, length, and channel per video plus playlist owner and totals). |
| [`youtube/recommended-shorts`](../models/youtube/recommended-shorts.md) | example: 0.001188 | sync | List recommended YouTube Shorts along with video titles, runtimes, URLs, and creator details using optional pagination… |
| [`youtube/search`](../models/youtube/search.md) | ~0.0005 | sync | Search YouTube and get matching videos (title, channel, views, length, publish time) as normalized JSON. |
| [`youtube/search-hashtag`](../models/youtube/search-hashtag.md) | ~0.0012 | sync | Search YouTube videos by hashtag with cursor pagination (title, channel, views, length, publish time). |
| [`youtube/search-shorts`](../models/youtube/search-shorts.md) | ~0.0012 | sync | Search YouTube Shorts by keyword and get matching Shorts (title, views, URL) with cursor pagination as normalized JSON. |
| [`youtube/top-games`](../models/youtube/top-games.md) | example: 0.045 | sync | List the most popular video games currently streamed on YouTube along with live viewer metrics. Accepts an optional… |
| [`youtube/trending-shorts`](../models/youtube/trending-shorts.md) | ~0.0012 | sync | List currently trending YouTube Shorts (title, channel, views, likes, duration). |
| [`youtube/video`](../models/youtube/video.md) | ~0.0008 | sync | Fetch a YouTube video or Short's metadata (title, channel, views, likes, duration, publish date) by URL or ID. |
| [`youtube/video-captions`](../models/youtube/video-captions.md) | 0.014286 / call | sync | Get available caption tracks for a YouTube video or request captions in SRT, XML, JSON3, or plain-text format. Use it… |
| [`youtube/video-comment`](../models/youtube/video-comment.md) | 0.014286 / call | sync | Get first-level comments for a YouTube video with sorting, locale options, and cursor pagination. Use it to review… |
| [`youtube/video-comments`](../models/youtube/video-comments.md) | ~0.0008 | sync | List the comments on a YouTube video or Short by URL with cursor pagination (text, author, likes, reply count). |
| [`youtube/video-detail`](../models/youtube/video-detail.md) | 0.014286 / call | sync | Get public details for a YouTube video identified by video ID. Use it to inspect a known video before further content… |
| [`youtube/video-sponsors`](../models/youtube/video-sponsors.md) | ~0.0012 | sync | Detect suspected sponsors and paid promotions in a YouTube video by URL (sponsor names, websites, confidence). |
| [`youtube/video-transcript`](../models/youtube/video-transcript.md) | ~0.0009 | sync | Fetch the transcript/captions of a YouTube video or Short by URL or ID. |
| [`youtube/video-transcript-full`](../models/youtube/video-transcript-full.md) | ~0.002 | sync | Fetch a YouTube video or Short transcript with timed segments and its provenance: whether the words are… |
| [`youtube/web-v2/channel-community-posts`](../models/youtube/web-v2/channel-community-posts.md) | 0.001 / call | sync | Returns community posts from a specific YouTube channel, including text content, polls, votes, and comment counts.… |
| [`youtube/web-v2/channel-description`](../models/youtube/web-v2/channel-description.md) | 0.001 / call | sync | Returns YouTube channel details including subscriber counts, video totals, view counts, joined date, and social links.… |
| [`youtube/web-v2/channel-id`](../models/youtube/web-v2/channel-id.md) | 0.001 / call | sync | Resolves a YouTube channel URL to its canonical channel ID. Accepts various channel URL structures including handle,… |
| [`youtube/web-v2/channel-shorts`](../models/youtube/web-v2/channel-shorts.md) | 0.001 / call (free quota) | sync | Returns a list of YouTube Shorts from a specified channel. Supports lookups by channel identifier or URL, optional… |
| [`youtube/web-v2/channel-url`](../models/youtube/web-v2/channel-url.md) | 0.001 / call | sync | Returns standard and vanity channel URLs for a specified YouTube channel. Takes a unique channel ID to look up the… |
| [`youtube/web-v2/channel-videos`](../models/youtube/web-v2/channel-videos.md) | 0.001 / call (free quota) | sync | Returns a list of videos for a specified YouTube channel, including title, duration, URLs, and view counts. Supports… |
| [`youtube/web-v2/general-search`](../models/youtube/web-v2/general-search.md) | 0.001 / call | sync | YouTube comprehensive search with multiple filter options for precise result filtering. |
| [`youtube/web-v2/general-search-v2`](../models/youtube/web-v2/general-search-v2.md) | 0.002 / call | sync | Returns YouTube search results matching a query keyword. Supports filtering by content type, upload date, duration,… |
| [`youtube/web-v2/post-comment-replies`](../models/youtube/web-v2/post-comment-replies.md) | 0.001 / call | sync | Returns second-level comment replies for a YouTube post. Supports pagination using continuation tokens, along with… |
| [`youtube/web-v2/post-comments`](../models/youtube/web-v2/post-comments.md) | 0.001 / call | sync | Returns comments from a YouTube community post with support for pagination, formatted output, and regional… |
| [`youtube/web-v2/post-detail`](../models/youtube/web-v2/post-detail.md) | 0.001 / call | sync | Returns detailed information for a YouTube community post, including post text, media attachments, and engagement… |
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
| [`zhihu/collection-contents`](../models/zhihu/collection-contents.md) | example: 0.045 | sync | List items saved within a public Zhihu collection using its web URL or numeric ID. The endpoint returns answers,… |
| [`zhihu/question-comments`](../models/zhihu/question-comments.md) | example: 0.001 | sync | List top-level comments posted on a Zhihu question using a question URL, answer URL, or numeric question ID. |
| [`zhihu/related-questions`](../models/zhihu/related-questions.md) | example: 0.001 | sync | List up to five related questions for a given Zhihu question URL or numeric identifier. |
| [`zhihu/search`](../models/zhihu/search.md) | 0.028571 / call | sync | Search Zhihu by keyword with optional result-type, sort, time-interval, topic-display, and offset controls. Use it to… |
| [`zhihu/user-articles`](../models/zhihu/user-articles.md) | 0.014286 / call | sync | Get articles published by a Zhihu user with offset pagination and publish-time or upvote sorting. Use it to browse a… |
| [`zhihu/user-columns`](../models/zhihu/user-columns.md) | example: 0.045 | sync | List the Zhihu columns associated with a user account using their profile link or user identifier. |
| [`zhihu/user-follow-collections`](../models/zhihu/user-follow-collections.md) | 0.014286 / call | sync | Get Zhihu collections followed by a user, with offset pagination. Use it to browse the collections associated with a… |
| [`zhihu/user-follow-columns`](../models/zhihu/user-follow-columns.md) | 0.014286 / call | sync | Get Zhihu columns followed by a user, with offset pagination. Use it to browse the columns associated with a known… |
| [`zhihu/user-follow-topics`](../models/zhihu/user-follow-topics.md) | 0.014286 / call | sync | Get Zhihu topics followed by a user, with offset pagination. Use it to browse the topics associated with a known… |
| [`zhihu/user-followees`](../models/zhihu/user-followees.md) | 0.014286 / call | sync | Get accounts followed by a Zhihu user, with offset pagination. Use it to explore the outgoing connections of a known… |
| [`zhihu/user-followers`](../models/zhihu/user-followers.md) | 0.014286 / call | sync | Get accounts that follow a Zhihu user, with offset pagination. Use it to explore the audience connections of a known… |
| [`zhihu/user-included-articles`](../models/zhihu/user-included-articles.md) | 0.014286 / call | sync | Get the included-article records exposed for a Zhihu user, with offset pagination. Use it to browse that account's… |
| [`zhihu/user-info`](../models/zhihu/user-info.md) | 0.014286 / call | sync | Get the public profile for a Zhihu user identified by URL token. Use it to inspect an account found through Zhihu… |
| [`zhihu/user-questions`](../models/zhihu/user-questions.md) | example: 0.045 | sync | List questions asked by a specific Zhihu user using their profile URL or profile ID. Returns question titles,… |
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
| [`zhuanzhuan/bestsellers`](../models/zhuanzhuan/bestsellers.md) | example: 0.045 | sync | Retrieve the top-selling product models over the trailing 30 days across categories on Zhuanzhuan, along with sub-rank… |
| [`zhuanzhuan/categories`](../models/zhuanzhuan/categories.md) | example: 0.0045 | sync | List categories, brands, or device models across the Zhuanzhuan catalog based on the selected hierarchy level. |
| [`zhuanzhuan/gold-price`](../models/zhuanzhuan/gold-price.md) | example: 0.025001 | sync | Get the current gold trade-in valuation and approximately 30 days of daily historical rates from Zhuanzhuan. This… |
| [`zhuanzhuan/item-detail`](../models/zhuanzhuan/item-detail.md) | example: 0.025001 | sync | Look up complete product specifications, pricing, seller statistics, and quality inspection reports for a Zhuanzhuan… |
| [`zhuanzhuan/market-price`](../models/zhuanzhuan/market-price.md) | example: 0.025001 | sync | Look up second-hand market valuations, active listing ranges, and weekly pricing trends for a specific product model ID. |

Page 29 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-28.md) · [Next page](api-30.md)
