# Data APIs with a shared daily allowance

200 endpoints across 25 platforms · snapshot 2026-12-27T12:27:24Z

Choose a platform, then open an endpoint for its schema and code examples. Required inputs are top-level fields. A dash means no required fields are listed.

The allowance is shared across eligible APIs in your organization. Calls beyond the allowance may be billed. Check current pricing and remaining calls before use.

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/) · [查询额度](https://sandbaseai.github.io/cli/zh/api-quota/) · [All platforms](../platforms/README.md)

[App Store (1)](#quota-app-store) · [Bilibili (10)](#quota-bilibili) · [Bing Maps (1)](#quota-bing-maps) · [Douyin (37)](#quota-douyin) · [DuckDuckGo (1)](#quota-duckduckgo) · [FRED (3)](#quota-fred) · [Google Play (1)](#quota-google-play) · [Instagram (24)](#quota-instagram) · [Kuaishou (6)](#quota-kuaishou) · [Lemon8 (3)](#quota-lemon8) · [Pipixia (4)](#quota-pipixia) · [Polymarket (21)](#quota-polymarket) · [Reddit (2)](#quota-reddit) · [Semrush (2)](#quota-semrush) · [Telegram (2)](#quota-telegram) · [Threads (4)](#quota-threads) · [TikTok (27)](#quota-tiktok) · [Toutiao (2)](#quota-toutiao) · [Twitter (6)](#quota-twitter) · [Weibo (15)](#quota-weibo) · [Xigua (1)](#quota-xigua) · [Yelp (1)](#quota-yelp) · [YouTube (11)](#quota-youtube) · [Zhihu (13)](#quota-zhihu) · [Zillow (2)](#quota-zillow)

<a name="quota-app-store"></a>

## App Store

[All App Store endpoints](../platforms/app-store.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=App%20Store%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`app-store/search`](../models/app-store/search.md) | `term` | 0.00015 |

<a name="quota-bilibili"></a>

## Bilibili

[All Bilibili endpoints](../platforms/bilibili.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Bilibili%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`bilibili/app/one-video`](../models/bilibili/app/one-video.md) | — | 0.001 |
| [`bilibili/app/search-all`](../models/bilibili/app/search-all.md) | `keyword` | 0.001 |
| [`bilibili/app/search-by-type`](../models/bilibili/app/search-by-type.md) | `keyword` | 0.001 |
| [`bilibili/web/general-search`](../models/bilibili/web/general-search.md) | `keyword`, `order`, `page`, `page_size` | 0.001 |
| [`bilibili/web/user-post-videos`](../models/bilibili/web/user-post-videos.md) | `uid` | 0.001 |
| [`bilibili/web/user-post-videos-v2`](../models/bilibili/web/user-post-videos-v2.md) | `uid` | 0.001 |
| [`bilibili/web/user-profile`](../models/bilibili/web/user-profile.md) | `uid` | 0.001 |
| [`bilibili/web/user-relation-stat`](../models/bilibili/web/user-relation-stat.md) | `uid` | 0.001 |
| [`bilibili/web/video-comments`](../models/bilibili/web/video-comments.md) | `bv_id` | 0.001 |
| [`bilibili/web/video-subtitle`](../models/bilibili/web/video-subtitle.md) | `a_id`, `c_id` | 0.001 |

<a name="quota-bing-maps"></a>

## Bing Maps

[All Bing Maps endpoints](../platforms/bing-maps.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Bing%20Maps%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`bing-maps/maps`](../models/bing-maps/maps.md) | — | 0.00015 |

<a name="quota-douyin"></a>

## Douyin

[All Douyin endpoints](../platforms/douyin.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Douyin%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`douyin/app-v3/brand-hot-search-list-detail`](../models/douyin/app-v3/brand-hot-search-list-detail.md) | `category_id` | 0.001 |
| [`douyin/app-v3/hashtag-video-list`](../models/douyin/app-v3/hashtag-video-list.md) | `ch_id` | 0.001 |
| [`douyin/app-v3/hot-search-list`](../models/douyin/app-v3/hot-search-list.md) | — | 0.001 |
| [`douyin/app-v3/music-video-list`](../models/douyin/app-v3/music-video-list.md) | `music_id` | 0.001 |
| [`douyin/app-v3/one-video`](../models/douyin/app-v3/one-video.md) | `aweme_id` | 0.001 |
| [`douyin/app-v3/one-video-by-share-url`](../models/douyin/app-v3/one-video-by-share-url.md) | `share_url` | 0.001 |
| [`douyin/app-v3/one-video-v2`](../models/douyin/app-v3/one-video-v2.md) | `aweme_id` | 0.001 |
| [`douyin/app-v3/one-video-v3`](../models/douyin/app-v3/one-video-v3.md) | `aweme_id` | 0.001 |
| [`douyin/app-v3/series-video-list`](../models/douyin/app-v3/series-video-list.md) | `series_id` | 0.001 |
| [`douyin/app-v3/user-post-videos`](../models/douyin/app-v3/user-post-videos.md) | `sec_user_id` | 0.001 |
| [`douyin/app-v3/user-profile`](../models/douyin/app-v3/user-profile.md) | `sec_user_id` | 0.001 |
| [`douyin/app-v3/user-series-list`](../models/douyin/app-v3/user-series-list.md) | — | 0.001 |
| [`douyin/app-v3/video-comment-replies`](../models/douyin/app-v3/video-comment-replies.md) | `comment_id`, `item_id` | 0.001 |
| [`douyin/app-v3/video-comments`](../models/douyin/app-v3/video-comments.md) | `aweme_id` | 0.001 |
| [`douyin/app-v3/video-mix-detail`](../models/douyin/app-v3/video-mix-detail.md) | `mix_id` | 0.001 |
| [`douyin/app-v3/video-mix-post-list`](../models/douyin/app-v3/video-mix-post-list.md) | `mix_id` | 0.001 |
| [`douyin/app-v3/video-statistics`](../models/douyin/app-v3/video-statistics.md) | `aweme_ids` | 0.001 |
| [`douyin/billboard/hot-account-list`](../models/douyin/billboard/hot-account-list.md) | — | 0.001 |
| [`douyin/billboard/hot-category-list`](../models/douyin/billboard/hot-category-list.md) | `billboard_type` | 0.001 |
| [`douyin/billboard/hot-total-hot-word-list`](../models/douyin/billboard/hot-total-hot-word-list.md) | — | 0.001 |
| [`douyin/billboard/hot-total-list`](../models/douyin/billboard/hot-total-list.md) | `page`, `page_size`, `type` | 0.001 |
| [`douyin/index/brand-valid-info`](../models/douyin/index/brand-valid-info.md) | `keyword_list` | 0.001 |
| [`douyin/index/item-query`](../models/douyin/index/item-query.md) | `query` | 0.001 |
| [`douyin/search/user-search-v2`](../models/douyin/search/user-search-v2.md) | — | 0.001 |
| [`douyin/web/live-im-fetch`](../models/douyin/web/live-im-fetch.md) | `room_id`, `user_unique_id` | 0.001 |
| [`douyin/web/one-video`](../models/douyin/web/one-video.md) | `aweme_id` | 0.001 |
| [`douyin/web/sec-user-id`](../models/douyin/web/sec-user-id.md) | `url` | 0.001 |
| [`douyin/web/series-aweme`](../models/douyin/web/series-aweme.md) | `content_type`, `count`, `offset` | 0.001 |
| [`douyin/web/user-fans-list`](../models/douyin/web/user-fans-list.md) | — | 0.001 |
| [`douyin/web/user-live-info-by-uid`](../models/douyin/web/user-live-info-by-uid.md) | `uid` | 0.001 |
| [`douyin/web/user-live-videos-by-room-id-v2`](../models/douyin/web/user-live-videos-by-room-id-v2.md) | `room_id` | 0.001 |
| [`douyin/web/user-live-videos-by-sec-uid`](../models/douyin/web/user-live-videos-by-sec-uid.md) | `sec_uid` | 0.001 |
| [`douyin/web/user-post-videos`](../models/douyin/web/user-post-videos.md) | `sec_user_id` | 0.001 |
| [`douyin/web/user-profile`](../models/douyin/web/user-profile.md) | `sec_user_id` | 0.001 |
| [`douyin/web/user-profile-by-uid`](../models/douyin/web/user-profile-by-uid.md) | `uid` | 0.001 |
| [`douyin/web/user-profile-v2`](../models/douyin/web/user-profile-v2.md) | `unique_id` | 0.001 |
| [`douyin/web/video-comments`](../models/douyin/web/video-comments.md) | `aweme_id` | 0.001 |

<a name="quota-duckduckgo"></a>

## DuckDuckGo

[All DuckDuckGo endpoints](../platforms/duckduckgo.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=DuckDuckGo%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`duckduckgo/maps`](../models/duckduckgo/maps.md) | `q` | 0.00015 |

<a name="quota-fred"></a>

## FRED

[All FRED endpoints](../platforms/fred.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=FRED%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`fred/series`](../models/fred/series.md) | `series_id` | 1e-05 |
| [`fred/series-observations`](../models/fred/series-observations.md) | `series_id` | 1e-05 |
| [`fred/series-search`](../models/fred/series-search.md) | `search_text` | 1e-05 |

<a name="quota-google-play"></a>

## Google Play

[All Google Play endpoints](../platforms/google-play.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Google%20Play%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`google-play/reviews`](../models/google-play/reviews.md) | `product_id` | 0.00015 |

<a name="quota-instagram"></a>

## Instagram

[All Instagram endpoints](../platforms/instagram.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Instagram%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`instagram/v1/music-posts`](../models/instagram/v1/music-posts.md) | — | 0.001 |
| [`instagram/v1/post-by-url`](../models/instagram/v1/post-by-url.md) | `post_url` | 0.001 |
| [`instagram/v1/user-info-by-id`](../models/instagram/v1/user-info-by-id.md) | `user_id` | 0.001 |
| [`instagram/v1/user-info-by-id-v2`](../models/instagram/v1/user-info-by-id-v2.md) | `user_id` | 0.001 |
| [`instagram/v1/user-info-by-username`](../models/instagram/v1/user-info-by-username.md) | `username` | 0.001 |
| [`instagram/v1/user-posts`](../models/instagram/v1/user-posts.md) | `user_id` | 0.001 |
| [`instagram/v2/comment-replies`](../models/instagram/v2/comment-replies.md) | `code_or_url`, `comment_id` | 0.002 |
| [`instagram/v2/hashtag-posts`](../models/instagram/v2/hashtag-posts.md) | `keyword` | 0.002 |
| [`instagram/v2/location-posts`](../models/instagram/v2/location-posts.md) | `location_id` | 0.002 |
| [`instagram/v2/post-comments`](../models/instagram/v2/post-comments.md) | `code_or_url` | 0.002 |
| [`instagram/v2/post-info`](../models/instagram/v2/post-info.md) | `code_or_url` | 0.002 |
| [`instagram/v2/post-likes`](../models/instagram/v2/post-likes.md) | `code_or_url` | 0.002 |
| [`instagram/v2/search-hashtags`](../models/instagram/v2/search-hashtags.md) | `keyword` | 0.002 |
| [`instagram/v2/search-locations`](../models/instagram/v2/search-locations.md) | `keyword` | 0.002 |
| [`instagram/v2/search-reels`](../models/instagram/v2/search-reels.md) | `keyword` | 0.002 |
| [`instagram/v2/similar-users`](../models/instagram/v2/similar-users.md) | — | 0.002 |
| [`instagram/v2/user-followers`](../models/instagram/v2/user-followers.md) | — | 0.002 |
| [`instagram/v2/user-following`](../models/instagram/v2/user-following.md) | — | 0.002 |
| [`instagram/v2/user-info`](../models/instagram/v2/user-info.md) | — | 0.002 |
| [`instagram/v2/user-posts`](../models/instagram/v2/user-posts.md) | — | 0.002 |
| [`instagram/v2/user-reels`](../models/instagram/v2/user-reels.md) | — | 0.002 |
| [`instagram/v2/user-stories`](../models/instagram/v2/user-stories.md) | — | 0.002 |
| [`instagram/v2/user-tagged-posts`](../models/instagram/v2/user-tagged-posts.md) | — | 0.002 |
| [`instagram/v3/user-id-by-username`](../models/instagram/v3/user-id-by-username.md) | `username` | 0.008 |

<a name="quota-kuaishou"></a>

## Kuaishou

[All Kuaishou endpoints](../platforms/kuaishou.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Kuaishou%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`kuaishou/app/music-ranking`](../models/kuaishou/app/music-ranking.md) | — | 0.001 |
| [`kuaishou/app/one-video`](../models/kuaishou/app/one-video.md) | `photo_id` | 0.001 |
| [`kuaishou/app/shopping-top-list`](../models/kuaishou/app/shopping-top-list.md) | — | 0.001 |
| [`kuaishou/app/user-live-info`](../models/kuaishou/app/user-live-info.md) | `user_id` | 0.001 |
| [`kuaishou/app/video-comment`](../models/kuaishou/app/video-comment.md) | `photo_id` | 0.001 |
| [`kuaishou/web/user-info`](../models/kuaishou/web/user-info.md) | `user_id` | 0.002 |

<a name="quota-lemon8"></a>

## Lemon8

[All Lemon8 endpoints](../platforms/lemon8.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Lemon8%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`lemon8/app/post-comment-list`](../models/lemon8/app/post-comment-list.md) | `group_id`, `item_id`, `media_id` | 0.001 |
| [`lemon8/app/search`](../models/lemon8/app/search.md) | `query` | 0.001 |
| [`lemon8/app/topic-post-list`](../models/lemon8/app/topic-post-list.md) | `category`, `category_parameter`, `hashtag_name` | 0.001 |

<a name="quota-pipixia"></a>

## Pipixia

[All Pipixia endpoints](../platforms/pipixia.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Pipixia%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`pipixia/app/home-feed`](../models/pipixia/app/home-feed.md) | — | 0.001 |
| [`pipixia/app/hot-search-board-list`](../models/pipixia/app/hot-search-board-list.md) | — | 0.001 |
| [`pipixia/app/post-detail`](../models/pipixia/app/post-detail.md) | `cell_id` | 0.001 |
| [`pipixia/app/search`](../models/pipixia/app/search.md) | `keyword` | 0.001 |

<a name="quota-polymarket"></a>

## Polymarket

[All Polymarket endpoints](../platforms/polymarket.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Polymarket%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`polymarket/comments`](../models/polymarket/comments.md) | — | 0.00044 |
| [`polymarket/comments-by-id`](../models/polymarket/comments-by-id.md) | `id` | 0.00044 |
| [`polymarket/comments-user-address`](../models/polymarket/comments-user-address.md) | `user_address` | 0.00044 |
| [`polymarket/events`](../models/polymarket/events.md) | — | 0.00044 |
| [`polymarket/events-by-id`](../models/polymarket/events-by-id.md) | `id` | 0.00044 |
| [`polymarket/events-keyset`](../models/polymarket/events-keyset.md) | — | 0.00044 |
| [`polymarket/events-slug`](../models/polymarket/events-slug.md) | `slug` | 0.00044 |
| [`polymarket/events-tags`](../models/polymarket/events-tags.md) | `id` | 0.00044 |
| [`polymarket/holders`](../models/polymarket/holders.md) | `condition` | 0.00044 |
| [`polymarket/live-volume`](../models/polymarket/live-volume.md) | `event_id` | 0.00044 |
| [`polymarket/markets`](../models/polymarket/markets.md) | — | 0.00044 |
| [`polymarket/markets-by-id`](../models/polymarket/markets-by-id.md) | `id` | 0.00044 |
| [`polymarket/markets-keyset`](../models/polymarket/markets-keyset.md) | — | 0.00044 |
| [`polymarket/markets-tags`](../models/polymarket/markets-tags.md) | `id` | 0.00044 |
| [`polymarket/oi`](../models/polymarket/oi.md) | `condition` | 0.00044 |
| [`polymarket/public-profile`](../models/polymarket/public-profile.md) | `address` | 0.00044 |
| [`polymarket/series`](../models/polymarket/series.md) | — | 0.00044 |
| [`polymarket/series-by-id`](../models/polymarket/series-by-id.md) | `id` | 0.00044 |
| [`polymarket/sports`](../models/polymarket/sports.md) | — | 0.00044 |
| [`polymarket/sports-market-types`](../models/polymarket/sports-market-types.md) | — | 0.00044 |
| [`polymarket/tags`](../models/polymarket/tags.md) | — | 0.00044 |

<a name="quota-reddit"></a>

## Reddit

[All Reddit endpoints](../platforms/reddit.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Reddit%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`reddit/app/dynamic-search`](../models/reddit/app/dynamic-search.md) | `query` | 0.001 |
| [`reddit/app/post-comments`](../models/reddit/app/post-comments.md) | `post_id` | 0.001 |

<a name="quota-semrush"></a>

## Semrush

[All Semrush endpoints](../platforms/semrush.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Semrush%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`semrush/domain-overview`](../models/semrush/domain-overview.md) | `domain`, `database` | 0.001 |
| [`semrush/keyword-overview`](../models/semrush/keyword-overview.md) | `phrase`, `database` | 0.001 |

<a name="quota-telegram"></a>

## Telegram

[All Telegram endpoints](../platforms/telegram.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Telegram%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`telegram/web/channel-posts`](../models/telegram/web/channel-posts.md) | `channel` | 0.001 |
| [`telegram/web/post-comments`](../models/telegram/web/post-comments.md) | `channel`, `post_id` | 0.001 |

<a name="quota-threads"></a>

## Threads

[All Threads endpoints](../platforms/threads.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Threads%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`threads/web/search-recent`](../models/threads/web/search-recent.md) | `query` | 0.002 |
| [`threads/web/user-info`](../models/threads/web/user-info.md) | `username` | 0.002 |
| [`threads/web/user-info-by-id`](../models/threads/web/user-info-by-id.md) | `user_id` | 0.002 |
| [`threads/web/user-posts`](../models/threads/web/user-posts.md) | `user_id` | 0.002 |

<a name="quota-tiktok"></a>

## TikTok

[All TikTok endpoints](../platforms/tiktok.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=TikTok%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`tiktok/ads/trends-hashtag-list`](../models/tiktok/ads/trends-hashtag-list.md) | — | 0.001 |
| [`tiktok/analytics/video-metrics`](../models/tiktok/analytics/video-metrics.md) | `item_id` | 0.001 |
| [`tiktok/app-v3/creator-search-insights`](../models/tiktok/app-v3/creator-search-insights.md) | — | 0.001 |
| [`tiktok/app-v3/creator-search-insights-detail`](../models/tiktok/app-v3/creator-search-insights-detail.md) | `query_id_str` | 0.001 |
| [`tiktok/app-v3/creator-search-insights-videos`](../models/tiktok/app-v3/creator-search-insights-videos.md) | `keyword` | 0.001 |
| [`tiktok/app-v3/general-search-result`](../models/tiktok/app-v3/general-search-result.md) | `keyword` | 0.001 |
| [`tiktok/app-v3/hashtag-search-result`](../models/tiktok/app-v3/hashtag-search-result.md) | `keyword` | 0.001 |
| [`tiktok/app-v3/hashtag-video-list`](../models/tiktok/app-v3/hashtag-video-list.md) | `ch_id` | 0.001 |
| [`tiktok/app-v3/live-daily-rank`](../models/tiktok/app-v3/live-daily-rank.md) | — | 0.001 |
| [`tiktok/app-v3/live-room-product-list`](../models/tiktok/app-v3/live-room-product-list.md) | `author_id`, `room_id` | 0.001 |
| [`tiktok/app-v3/music-video-list`](../models/tiktok/app-v3/music-video-list.md) | `music_id` | 0.001 |
| [`tiktok/app-v3/user-follower-list`](../models/tiktok/app-v3/user-follower-list.md) | — | 0.001 |
| [`tiktok/app-v3/user-following-list`](../models/tiktok/app-v3/user-following-list.md) | — | 0.001 |
| [`tiktok/app-v3/user-post-videos`](../models/tiktok/app-v3/user-post-videos.md) | — | 0.001 |
| [`tiktok/app-v3/user-post-videos-v2`](../models/tiktok/app-v3/user-post-videos-v2.md) | — | 0.001 |
| [`tiktok/app-v3/user-profile`](../models/tiktok/app-v3/user-profile.md) | — | 0.001 |
| [`tiktok/app-v3/video-comments`](../models/tiktok/app-v3/video-comments.md) | `aweme_id` | 0.001 |
| [`tiktok/shop-web/product-detail-v2`](../models/tiktok/shop-web/product-detail-v2.md) | `product_id` | 0.001 |
| [`tiktok/shop-web/product-id-by-share-link`](../models/tiktok/shop-web/product-id-by-share-link.md) | `share_link` | 0.001 |
| [`tiktok/shop-web/search-products-list`](../models/tiktok/shop-web/search-products-list.md) | `search_word` | 0.001 |
| [`tiktok/shop-web/search-products-list-v2`](../models/tiktok/shop-web/search-products-list-v2.md) | `search_word` | 0.001 |
| [`tiktok/web/live-room-id`](../models/tiktok/web/live-room-id.md) | `live_room_url` | 0.001 |
| [`tiktok/web/post-detail`](../models/tiktok/web/post-detail.md) | `itemId` | 0.001 |
| [`tiktok/web/search-photo`](../models/tiktok/web/search-photo.md) | `keyword` | 0.001 |
| [`tiktok/web/user-post`](../models/tiktok/web/user-post.md) | `secUid` | 0.001 |
| [`tiktok/web/user-profile`](../models/tiktok/web/user-profile.md) | — | 0.001 |
| [`tiktok/web/user-repost`](../models/tiktok/web/user-repost.md) | `secUid` | 0.001 |

<a name="quota-toutiao"></a>

## Toutiao

[All Toutiao endpoints](../platforms/toutiao.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Toutiao%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`toutiao/app/user-info`](../models/toutiao/app/user-info.md) | `user_id` | 0.001 |
| [`toutiao/app/video-info`](../models/toutiao/app/video-info.md) | `group_id` | 0.001 |

<a name="quota-twitter"></a>

## Twitter

[All Twitter endpoints](../platforms/twitter.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Twitter%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`twitter/web/retweet-user-list`](../models/twitter/web/retweet-user-list.md) | `tweet_id` | 0.001 |
| [`twitter/web/search-timeline`](../models/twitter/web/search-timeline.md) | `keyword` | 0.001 |
| [`twitter/web/trending`](../models/twitter/web/trending.md) | — | 0.001 |
| [`twitter/web/tweet-detail`](../models/twitter/web/tweet-detail.md) | `tweet_id` | 0.001 |
| [`twitter/web/user-post-tweet`](../models/twitter/web/user-post-tweet.md) | — | 0.001 |
| [`twitter/web/user-profile`](../models/twitter/web/user-profile.md) | — | 0.001 |

<a name="quota-weibo"></a>

## Weibo

[All Weibo endpoints](../platforms/weibo.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Weibo%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`weibo/app/hot-search`](../models/weibo/app/hot-search.md) | — | 0.001 |
| [`weibo/app/status-detail`](../models/weibo/app/status-detail.md) | `status_id` | 0.001 |
| [`weibo/app/status-likes`](../models/weibo/app/status-likes.md) | `status_id` | 0.001 |
| [`weibo/app/user-timeline`](../models/weibo/app/user-timeline.md) | `uid` | 0.001 |
| [`weibo/app/video-detail`](../models/weibo/app/video-detail.md) | `mid` | 0.001 |
| [`weibo/web-v2/advanced-search`](../models/weibo/web-v2/advanced-search.md) | `q` | 0.001 |
| [`weibo/web-v2/hot-search`](../models/weibo/web-v2/hot-search.md) | — | 0.001 |
| [`weibo/web-v2/hot-search-summary`](../models/weibo/web-v2/hot-search-summary.md) | — | 0.0015 |
| [`weibo/web-v2/post-comments`](../models/weibo/web-v2/post-comments.md) | `id` | 0.001 |
| [`weibo/web-v2/post-detail`](../models/weibo/web-v2/post-detail.md) | `id` | 0.001 |
| [`weibo/web-v2/post-sub-comments`](../models/weibo/web-v2/post-sub-comments.md) | `id` | 0.001 |
| [`weibo/web-v2/realtime-search`](../models/weibo/web-v2/realtime-search.md) | `query` | 0.001 |
| [`weibo/web-v2/search-user-posts`](../models/weibo/web-v2/search-user-posts.md) | `uid` | 0.001 |
| [`weibo/web-v2/user-info`](../models/weibo/web-v2/user-info.md) | — | 0.001 |
| [`weibo/web-v2/user-posts`](../models/weibo/web-v2/user-posts.md) | `uid` | 0.001 |

<a name="quota-xigua"></a>

## Xigua

[All Xigua endpoints](../platforms/xigua.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Xigua%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`xigua/app-v2/search-video`](../models/xigua/app-v2/search-video.md) | `keyword` | 0.001 |

<a name="quota-yelp"></a>

## Yelp

[All Yelp endpoints](../platforms/yelp.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Yelp%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`yelp/search`](../models/yelp/search.md) | `find_loc` | 0.00015 |

<a name="quota-youtube"></a>

## YouTube

[All YouTube endpoints](../platforms/youtube.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=YouTube%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`youtube/web-v2/channel-shorts`](../models/youtube/web-v2/channel-shorts.md) | — | 0.001 |
| [`youtube/web-v2/channel-videos`](../models/youtube/web-v2/channel-videos.md) | `channel_id` | 0.001 |
| [`youtube/web-v2/search-channels`](../models/youtube/web-v2/search-channels.md) | — | 0.001 |
| [`youtube/web-v2/search-suggestions`](../models/youtube/web-v2/search-suggestions.md) | `keyword` | 0.001 |
| [`youtube/web-v2/shorts-search-v2`](../models/youtube/web-v2/shorts-search-v2.md) | — | 0.002 |
| [`youtube/web-v2/signed-stream-url`](../models/youtube/web-v2/signed-stream-url.md) | `itag` | 0.001 |
| [`youtube/web-v2/video-info`](../models/youtube/web-v2/video-info.md) | `video_id` | 0.001 |
| [`youtube/web-v2/video-info-v2`](../models/youtube/web-v2/video-info-v2.md) | — | 0.001 |
| [`youtube/web-v2/video-streams`](../models/youtube/web-v2/video-streams.md) | — | 0.001 |
| [`youtube/web/channel-info`](../models/youtube/web/channel-info.md) | `channel_id` | 0.001 |
| [`youtube/web/search-video`](../models/youtube/web/search-video.md) | `search_query` | 0.001 |

<a name="quota-zhihu"></a>

## Zhihu

[All Zhihu endpoints](../platforms/zhihu.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Zhihu%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`zhihu/web/answer-detail`](../models/zhihu/web/answer-detail.md) | `answer_id` | 0.001 |
| [`zhihu/web/article-search-v3`](../models/zhihu/web/article-search-v3.md) | `keyword` | 0.001 |
| [`zhihu/web/column-article-detail`](../models/zhihu/web/column-article-detail.md) | `article_id` | 0.001 |
| [`zhihu/web/column-articles`](../models/zhihu/web/column-articles.md) | `column_id` | 0.001 |
| [`zhihu/web/hot-list`](../models/zhihu/web/hot-list.md) | — | 0.001 |
| [`zhihu/web/question-answers`](../models/zhihu/web/question-answers.md) | `question_id` | 0.001 |
| [`zhihu/web/question-detail`](../models/zhihu/web/question-detail.md) | `question_id` | 0.001 |
| [`zhihu/web/salt-search-v3`](../models/zhihu/web/salt-search-v3.md) | `keyword` | 0.001 |
| [`zhihu/web/search-suggest`](../models/zhihu/web/search-suggest.md) | `keyword` | 0.001 |
| [`zhihu/web/topic-search-v3`](../models/zhihu/web/topic-search-v3.md) | `keyword` | 0.001 |
| [`zhihu/web/user-answers`](../models/zhihu/web/user-answers.md) | `user_url_token` | 0.001 |
| [`zhihu/web/user-follow-topics`](../models/zhihu/web/user-follow-topics.md) | `user_url_token` | 0.001 |
| [`zhihu/web/user-search-v3`](../models/zhihu/web/user-search-v3.md) | `keyword` | 0.001 |

<a name="quota-zillow"></a>

## Zillow

[All Zillow endpoints](../platforms/zillow.md) · [Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q=Zillow%20free%20API)

| Endpoint and code | Required inputs | Listed USD per call |
|---|---|---|
| [`zillow/agent-profile`](../models/zillow/agent-profile.md) | `url` | 0.0008 |
| [`zillow/property-details`](../models/zillow/property-details.md) | `url` | 0.0008 |
