# Mastodon Trending Posts API: pricing, parameters and code examples

`mastodon/trending` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ftrending#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List currently trending posts from a chosen Mastodon instance. Accepts an optional instance domain, result limit, and pagination token.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/trending", {});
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
	result, err := c.Run(ctx, "mastodon/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `instance` | string |  | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns trending statuses, author profiles, and engagement statistics from a Mastodon community. Calls query mastodon.social by default or any designated server domain. Output includes post copy, reblog counts, reply counts, and attached media links.

### Use cases

- Track viral discussions and emergent topics across specific Mastodon servers.
- Monitor engagement metrics such as reblogs, favorites, and replies on top-performing posts.
- Collect trending hashtags and post text for social sentiment analysis.
- Feed popular decentralized content into external community dashboards or readers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep the two values consistent. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.-x2lFa3OyZLNTsNgWs8F8el_VMyBvYJIjoMDcMI4snVNOmycViO5HYWbcwr7c1qc8W_03Y9Co3QvsgUZJZXk1D23g1GBvFMGojMaHOG5h9g0du-Qnjf7QdN7dCrYDrzgp9iCtfFTBq7Fer3UY9NK7-8m4...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "author_name": "n1k0",
      "author_url": "https://mamot.fr/@n1k0",
      "author_username": "n1k0",
      "comment_count": 6,
      "id": "117856994754853214",
      "instance": "mastodon.social",
      "language": "en",
      "like_count": 49,
      "media_urls": [
        "https://files.mastodon.social/cache/media_attachments/files/117/856/993/563/583/005/small/375575cde983e06b.png"
      ],
      "platform": "mastodon",
      "posted_at": "2026-12-27T07:03:23+00:00",
      "reblog_count": 99,
      "text": "this is the clearest overview of the current state of the ai race you'll see today",
      "url": "https://mamot.fr/@n1k0/117856993528427626"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the Mastodon status. |
| `results[].text` | Full text content of the trending post. |
| `results[].author_username` | Account handle of the post author. |
| `results[].reblog_count` | Total count of boosts or reblogs for the post. |
| `results[].like_count` | Total count of favorites or likes recorded on the post. |
| `results[].comment_count` | Total count of direct replies on the post. |
| `results[].hashtags[]` | Individual hashtags found in the post text. |
| `results[].media_urls[]` | Direct URLs to attached media files. |
| `next_page_token` | Token string used in the next request to fetch the subsequent page of results. |

### Notes

- Specify the instance parameter as a clean domain name without protocols or paths, such as mastodon.social.
- Fields such as language and hashtags may not appear in the response for every post.
- Pass next_page_token into page_token to fetch additional rows; each token remains valid for 24 hours.
- The limit parameter controls the number of items per response and accepts values from 1 to 100 with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/trending.json`](../../../catalog/models/mastodon/trending.json) · Store page: https://www.sandbase.ai/model/mastodon/trending
