# iQIYI API: 10 endpoints with pricing and code examples

Call 10 iQIYI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`iqiyi/album`](../models/iqiyi/album.md) | Search for iQIYI movies, series, and variety show albums using keywords, titles, or cast names. Returns localized metadata, cast credits,… | from $0.002084 to $0.01042 per run, depending on parameters |
| [`iqiyi/album-episodes`](../models/iqiyi/album-episodes.md) | List episodes for an iQIYI show album, including episode titles, descriptions, durations, and streaming URLs. | from $0.002146 per run, depending on parameters |
| [`iqiyi/hot-lists`](../models/iqiyi/hot-lists.md) | List trending titles across iQIYI search categories, including TV series, movies, and animations. Filter by category name and specify the… | from $0.011749 per run, depending on parameters |
| [`iqiyi/library`](../models/iqiyi/library.md) | List titles from the iQIYI catalog filtered by category, release year, access tier, and sorting preference. Returns video metadata such as… | from $0.061791 per run, depending on parameters |
| [`iqiyi/search`](../models/iqiyi/search.md) | Search iQIYI for videos matching keyword queries with optional filters for category, upload date, quality, and source site. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`iqiyi/search-suggest`](../models/iqiyi/search-suggest.md) | Search iQIYI for autocomplete suggestions and recommended video titles using a text query. | from $0.0045 per run, depending on parameters |
| [`iqiyi/toplist`](../models/iqiyi/toplist.md) | List ranked video titles from the iQIYI live popularity chart based on category and row count. | from $0.054 per run, depending on parameters |
| [`iqiyi/trending-searches`](../models/iqiyi/trending-searches.md) | List current trending search queries on iQIYI along with their ranks and click counts. An optional limit parameter controls the maximum… | from $0.0045 per run, depending on parameters |
| [`iqiyi/video`](../models/iqiyi/video.md) | Get metadata, engagement metrics, cast listings, and series context for an iQIYI video using its playback URL. | from $0.002084 per run, depending on parameters |
| [`iqiyi/video-heat`](../models/iqiyi/video-heat.md) | Look up iQIYI popularity heat scores for specified video and album identifiers. | from $0.001 per run, depending on parameters |

## Quick start

[Preview `iqiyi/album` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=iqiyi%2Falbum) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/album", "keyword": "电影"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
