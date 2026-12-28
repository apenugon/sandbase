# Steam Game News API: pricing, parameters and code examples

`steam/game-news` · data API · Steam · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/steam.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=steam%2Fgame-news#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Latest announcements or patch notes for a game.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fgame-news#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fgame-news#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steam/game-news", "appid": 1245620}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('steam/game-news', {'appid': 1245620})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("steam/game-news", {
  "appid": 1245620
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "steam/game-news", sandbase.Params{
		"appid": 1245620,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/steam/game-news` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `appid` | number | yes | Steam application id, e.g. 1245620 for ELDEN RING.  |
| `count` | number |  | Items per page, 1 to 50. Default 10.  |
| `before` | number |  | Only items posted before this unix time (seconds); use next_before from the previous page.  |
| `max_length` | number |  | Maximum characters of contents per item; 0 returns full contents. Default 500.  |
| `official_only` | boolean |  | Only steam_community_announcements (developer posts), dropping third-party feeds. Default false.  |

## Details

Returns recent news entries, patch notes, and community announcements for a specific Steam application ID. It supports filtering for official developer announcements and provides truncated or full post contents. Pass an appid and optional pagination parameters like count and before to retrieve entries.

### Use cases

- Track the latest official game patch notes and developer announcements.
- Aggregate gaming news and third-party feed updates for a title.
- Build a changelog or updates feed inside a custom game tracker dashboard.
- Archive historical announcements by paginating backwards through past posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/steam/game-news" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"appid": 1245620, "count": 3}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `appid` | number | Yes | Steam application id, e.g. 1245620 for ELDEN RING. |
| `before` | number | No | Only items posted before this unix time (seconds); use next_before from the previous page. |
| `count` | number | No | Items per page, 1 to 50. Default 10. |
| `max_length` | number | No | Maximum characters of contents per item; 0 returns full contents. Default 500. |
| `official_only` | boolean | No | Only steam_community_announcements (developer posts), dropping third-party feeds. Default false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "appid": 1245620,
  "count": 3,
  "items": [
    {
      "author": null,
      "contents": "Игра Elden Ring вернула себе первое место в еженедельном чарте самых продаваемых игр Steam (без учёта дохода от бесплатных проектов) за 52-ю неделю 2026 года...",
      "date": 1797952875,
      "feed_label": "PlayGround.ru - официальная группа",
      "feed_name": "PlayGround.ru - официальная группа",
      "feed_type": 0,
      "gid": "1852363463751817",
      "is_external_url": true,
      "store_url": "https://store.steampowered.com/news/app/1245620/view/1852363463751817",
      "title": "Elden Ring возглавила чарты Steam благодаря скидке",
      "url": "https://steamstore-a.akamaihd.net/news/externalpost/PlayGround.ru - официальная группа/1852363463751817"
    }
  ],
  "next_before": 1797929999,
  "observed_at_ms": 1798333182129,
  "total": 784
}
```

### Response fields

| Field | Meaning |
|---|---|
| `appid` | Steam application identifier for the queried game. |
| `count` | Number of news items returned in the current response page. |
| `total` | Total count of news items available for this application. |
| `next_before` | Unix timestamp in seconds to supply to the before parameter for fetching the next page of older items. |
| `observed_at_ms` | Timestamp when the response was generated, in milliseconds since the Unix epoch. |
| `items[].gid` | Unique string identifier for the news post. |
| `items[].title` | Headline of the news article or announcement. |
| `items[].contents` | Body text or HTML snippet of the post, truncated according to the max_length parameter. |
| `items[].date` | Publication timestamp in seconds since the Unix epoch. |
| `items[].feed_name` | Identifier of the source feed, such as steam_community_announcements for official posts. |

### Notes

- Set official_only to true to restrict results to developer announcements and exclude external syndicated feeds.
- Paginate backward through older news by passing the returned next_before timestamp into the before request parameter.
- Control content length with max_length; setting it to 0 returns the full text without truncation.
- To look up game IDs before fetching news, browse titles with [steam/browse-games](/apis/steam/browse-games).
- Data comes from Steam and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/steam/game-news.json`](../../../catalog/models/steam/game-news.json) · Store page: https://www.sandbase.ai/model/steam/game-news
