# Patreon Category Creator Rankings API: pricing, parameters and code examples

`patreon/explore` · data API · Patreon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/patreon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=patreon%2Fexplore#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List ranked creators within a specific Patreon directory category. Requires a category identifier such as podcasts or top-1000.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fexplore#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fexplore#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patreon/explore", "category": "podcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('patreon/explore', {'category': 'podcasts'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("patreon/explore", {
  "category": "podcasts"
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
	result, err := c.Run(ctx, "patreon/explore", sandbase.Params{
		"category": "podcasts",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/patreon/explore` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `category` | string | yes | Selects the creator directory category for the explore action using exact allowed values such as 3d-printing, crafts-diy, drawing-painting, dance-theater, magazine, top-1000, video, and adult-prefixed categories.…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves ranked creator profiles filtered by directory category. It outputs campaign statistics including patron counts, rankings, and operational duration. Specify a category slug and an optional page size to navigate results.

### Use cases

- Track top-ranked creators and their patron totals across categories like podcasts or video.
- Analyze how long high-ranking creators have operated their campaigns.
- Discover emerging creator accounts within specific creative niches.
- Benchmark competitor patron counts against category leaders.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/patreon/explore" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "podcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | Selects the creator directory category for the explore action using exact allowed values such as 3d-printing, crafts-diy, drawing-painting, dance-theater, magazine, top-1000, video, and adult-prefixed categories. Including category in profile, user_posts, or search does not enable category filtering on those actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "explore",
  "count": 20,
  "next_page_token": "pt1.6k88OX25sd94XJRj4zd3f6gAXViakZefV1kzeejGumOe5xVAi9nDDW12aNG6irZrDhZaBWjQTte7HFLj5y07BbTdxgrtcVR-qbs0Hwmxmn66KELTShnOWmygyj6O364ZN4vyXCDZY3zNmvikwBk0BP2lB...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "patreon",
  "results": [
    {
      "category": "podcasts",
      "days_running": 2615,
      "name": "Matt and Shane's Secret Podcast",
      "patron_count": 143610,
      "platform": "patreon",
      "published_at": "2019-09-21T17:12:46+00:00",
      "rank": 1,
      "tagline": "Creating Hot Casts (MSsecretpod)",
      "url": "https://www.patreon.com/MSsecretpod",
      "vanity": "MSsecretpod"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the creator within the requested category ranking. |
| `results[].name` | Display name of the creator or campaign. |
| `results[].patron_count` | Total active patrons currently supporting the campaign. |
| `results[].category` | Directory category assigned to the creator. |
| `results[].days_running` | Total number of days elapsed since the campaign launched. |
| `results[].published_at` | Timestamp marking when the campaign became publicly active. |
| `results[].tagline` | Short promotional line or summary for the campaign. |
| `results[].url` | Direct web address of the creator's page. |
| `results[].vanity` | Custom identifier used in the creator's URL path. |
| `next_page_token` | Opaque string required to fetch the subsequent page of results. |

### Notes

- The category parameter requires exact allowed values such as podcasts, top-1000, or crafts-diy.
- The limit parameter controls the number of returned rows from 1 to 50, defaulting to 20.
- For pagination, pass the next_page_token string into page_token while keeping other parameters identical.
- Tokens remain valid for 24 hours, and the final page omits next_page_token.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/patreon/explore.json`](../../../catalog/models/patreon/explore.json) · Store page: https://www.sandbase.ai/model/patreon/explore
