# Mastodon Hashtag Posts API: pricing, parameters and code examples

`mastodon/hashtag` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fhashtag#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Get public posts tagged with a specific hashtag from a target Mastodon instance. Provide a hashtag without the hash symbol to return matching post contents, authors, and engagement statistics.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fhashtag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fhashtag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/hashtag", "hashtag": "art"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/hashtag', {'hashtag': 'art'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/hashtag", {
  "hashtag": "art"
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
	result, err := c.Run(ctx, "mastodon/hashtag", sandbase.Params{
		"hashtag": "art",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/hashtag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `hashtag` | string | yes | Specifies the topic tag without the leading # to fetch the hashtag timeline on a target instance. Excludes boosts and replies, so it does not represent a complete sample of federated network tags.  |
| `instance` | string |  | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API retrieves public timeline posts associated with a chosen hashtag on a given Mastodon instance. It requires a hashtag string without the leading hash mark and allows filtering by instance domain. The output excludes boosts and direct replies.

### Use cases

- Monitor public sentiment and conversations surrounding a specific topic or event.
- Track brand or campaign hashtag usage across decentralized Fediverse servers.
- Aggregate recent media and photography posts tagged with specific art or culture terms.
- Analyze engagement metrics such as like and reblog counts for trending topic tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/hashtag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hashtag": "art"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `hashtag` | string | Yes | Specifies the topic tag without the leading # to fetch the hashtag timeline on a target instance. Excludes boosts and replies, so it does not represent a complete sample of federated network tags. |
| `instance` | string | No | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep the two values consistent. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hashtag",
  "count": 20,
  "next_page_token": "pt1.ZSwr9wcmH3izu5u5TUP1AGgfq8OelCTLMrsi8ose09WB_GSb8KMU06yok6JYceylqTcpL8NOiKhT8b748YVXFcj2apcPs5MW1dIhIVk3Mvp58UHT6AFDX6pSfk_pmRoLti0XjCs9xJ8vBl7a9qhg4dyCS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "author_name": "Harvard Art Roulette",
      "author_url": "https://zirk.us/@HarvardArtRoulette",
      "author_username": "HarvardArtRoulette@zirk.us",
      "comment_count": 0,
      "hashtags": [
        "art"
      ],
      "id": "117857453957126523",
      "instance": "mastodon.social",
      "is_reblog": false,
      "language": "en",
      "like_count": 0,
      "media_urls": [
        "https://files.mastodon.social/cache/media_attachments/files/117/857/453/881/601/502/original/0ed12efc44de4810.jpg"
      ],
      "platform": "mastodon",
      "posted_at": "2026-12-27T09:00:24+00:00",
      "reblog_count": 1,
      "text": "Electric Discharge-Holtz Machine\nO.P. Watts (active 1890s), American\n1899\nhttps://www.harvardartmuseums.org/collections/object/284037\n#Art #Design #Museum #G...",
      "url": "https://zirk.us/@HarvardArtRoulette/117857453643948499"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the post on the specified instance. |
| `results[].author_username` | The username and domain handle of the post's author. |
| `results[].text` | The plain text body content of the post. |
| `results[].hashtags[]` | List of hashtags included in the post. |
| `results[].media_urls[]` | Direct URLs to images or media attachments included in the post. |
| `results[].posted_at` | The timestamp indicating when the post was shared, formatted in ISO 8601. |
| `results[].reblog_count` | The total number of times the post has been shared or boosted. |
| `results[].like_count` | The total number of favorites or likes the post has received. |
| `next_page_token` | A pagination token used to fetch the subsequent set of results. |

### Notes

- Provide the hashtag value without the leading '#' symbol.
- Results exclude boosts and replies, showing only original posts.
- To retrieve subsequent pages, pass the next_page_token value into the page_token parameter with other parameters unchanged.
- The limit parameter controls the number of returned posts between 1 and 100, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/hashtag.json`](../../../catalog/models/mastodon/hashtag.json) · Store page: https://www.sandbase.ai/model/mastodon/hashtag
