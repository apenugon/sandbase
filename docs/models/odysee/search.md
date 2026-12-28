# Odysee Video Search API: pricing, parameters and code examples

`odysee/search` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fsearch#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for videos on Odysee by keyword and retrieve metadata including channel details, durations, and view counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/search", "keyword": "open source hardware"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/search', {'keyword': 'open source hardware'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/search", {
  "keyword": "open source hardware"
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
	result, err := c.Run(ctx, "odysee/search", sandbase.Params{
		"keyword": "open source hardware",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies the video search query string for the search action. The trending action does not take a keyword parameter. search does not take the sort option used for channel lists.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns matching Odysee videos for a specified text query. Each entry includes video titles, URLs, media durations, descriptions, and channel identifiers. A page token allows traversal across full result sets.

### Use cases

- Track video coverage on specific topics across decentralized media platforms.
- Index Odysee content for external video aggregators and search directories.
- Monitor brand or product mentions across creator channels.
- Gather metadata to analyze audience view metrics on niche topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "open source hardware"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the video search query string for the search action. The trending action does not take a keyword parameter. search does not take the sort option used for channel lists. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.6tJBIEytQmkgT62wFccwv7PfS62I9wX-NyBNkhPyZkNP4VgJDw_vY4yL31YIsY4Hv9760JvVg9Qu8N1NuME0kG-Cdo5DV87A9pizZ5nlXFfOYheFMX12Zm9WzkK9Ze6fr7F68YzZqXpIP2kh1kdduGJVk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "4967034d0978c239b6e0bd4b1fea04d918c13a10",
      "channel_name": "@eevblog2",
      "channel_url": "https://odysee.com/@eevblog2:4",
      "description": "Tangem Open Source Bitcoin Crypto Hardware Wallet REVIEW. \nhttps://github.com/tangem\n10% off using my code CBYD9U\nhttps://tangem.com\n\nAlso 10% off at the EEV...",
      "duration_sec": 1311,
      "duration_seconds": 1311,
      "id": "e7ac616feae534013e35525bb3a1cd5b8785bf85",
      "platform": "odysee",
      "published_at": "2026-05-15T06:28:32+00:00",
      "thumbnail_url": "https://thumbnails.lbry.com/dSek3p8gyv4",
      "title": "Tangem Open Source Crypto Bitcoin Hardware Wallet REVIEW",
      "url": "https://odysee.com/@eevblog2:4/tangem-open-source-crypto-bitcoin-2:e",
      "view_count": 70
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the video claim. |
| `results[].title` | The title of the video. |
| `results[].url` | The direct web address of the video on Odysee. |
| `results[].channel_name` | The display handle of the channel hosting the video. |
| `results[].channel_url` | The web address of the channel page. |
| `results[].duration_seconds` | The total run time of the video in seconds. |
| `results[].published_at` | The timestamp when the video was released. |
| `results[].view_count` | The recorded view count, which may be absent on some records. |
| `next_page_token` | The token to supply in subsequent requests to retrieve the next page of results. |

### Notes

- The limit parameter controls the number of items per page from 1 to 50, defaulting to 20.
- To request the next page, provide the exact next_page_token string and keep all other parameters unchanged.
- Page tokens expire after 24 hours, and the final page contains no next_page_token value.
- Fields such as view_count may be omitted in some video items.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/search.json`](../../../catalog/models/odysee/search.json) · Store page: https://www.sandbase.ai/model/odysee/search
