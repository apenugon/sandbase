# Naver API: 14 endpoints with pricing and code examples

Call 14 Naver endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`naver/ai-mode`](../models/naver/ai-mode.md) | Get Naver's AI-generated answer for a query with the answer text, cited sources and follow-up token for continuing the conversation. | $0.01 per call |
| [`naver/ai-overview`](../models/naver/ai-overview.md) | Naver's AI-generated overview answer for a search query, with the cited sources. | $0.015 per call |
| [`naver/blog-get-blog`](../models/naver/blog-get-blog.md) | You have a blog_id and need the blog's identity, size or category numbers for list_blog_posts. | about $0.01 per call |
| [`naver/blog-get-post`](../models/naver/blog-get-post.md) | You have a post URL or its blog_id and log_no (from search_posts or list_blog_posts) and need the exact title and text. | about $0.01 per call |
| [`naver/blog-get-post-comments`](../models/naver/blog-get-post-comments.md) | You have blog_id and log_no and need reader comments; comment_count on get_post says whether there are any. | about $0.01 per call |
| [`naver/blog-list-blog-posts`](../models/naver/blog-list-blog-posts.md) | You have a blog_id and want its recent posts or a category's posts. | about $0.01 per call |
| [`naver/blog-search`](../models/naver/blog-search.md) | Search up to five enriched Naver blog results by keyword with stable cursor pagination: result rank, title, excerpt, post and blogger… | about $0.032 per call |
| [`naver/blog-search-blogs`](../models/naver/blog-search-blogs.md) | You know a blogger or blog name but not its blog_id. | about $0.01 per call |
| [`naver/maps`](../models/naver/maps.md) | Search places on Naver Maps by keyword around a location, with name, category, rating, reviews, address, phone and booking options. | $0.01 per call |
| [`naver/place-detail`](../models/naver/place-detail.md) | After place_search, or with an id from a pcmap.place.naver.com / m.place.naver.com / map.naver.com/p/entry/place URL. | about $0.01 per call |
| [`naver/place-photos`](../models/naver/place-photos.md) | Images of one place. | about $0.01 per call |
| [`naver/place-review-stats`](../models/naver/place-review-stats.md) | Aggregate review signals for one place without paging the feed. | about $0.01 per call |
| [`naver/place-visitor-reviews`](../models/naver/place-visitor-reviews.md) | The review feed of one place. | about $0.01 per call |
| [`naver/search`](../models/naver/search.md) | Get Naver web results for a query with organic results, news, blogs, knowledge panels and other Naver sections. | $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/ai-mode", "query": "서울 맛집 추천"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
