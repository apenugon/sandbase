# Dribbble Shot Search API: pricing, parameters and code examples

`dribbble/shots` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fshots#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search design shots on Dribbble using keywords to retrieve project previews, designer information, and engagement metrics.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=24 | 0.002084 |
| limit=60 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(60.0, Math.max(1.0, (params.limit ?? 24) * 1.0)) / 24.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fshots#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fshots#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/shots", "keyword": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/shots', {'keyword': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/shots", {
  "keyword": "coffee"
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
	result, err := c.Run(ctx, "dribbble/shots", sandbase.Params{
		"keyword": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/shots` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts design work lists in shots actions; allowed values are popular, newest, and most_viewed. When passed to profile actions, this parameter has no verified sorting effect on user objects and should not be relied upon.  |
| `limit` | integer |  | Rows to return, 1 to 60 (default 24). Billed per block of 24 rows. default `24`; range 1–60 |
| `query` | string |  | Alias for search terms in shots actions. The keyword parameter takes precedence and remains required; this field is not used for category selection in designer directory searches.  |
| `keyword` | string | yes | Serves as the design work search term in shots queries, or as the fallback designer category in search queries when category is omitted. Can be left empty when only browsing the designer directory.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns design works and portfolio shots from Dribbble matching specified search keywords. It provides shot titles, image links, author details, tags, and engagement counts. Users can customize results using sort modes and page size limits.

### Use cases

- Collect inspiration and reference designs matching specific UI or branding keywords.
- Track view counts and likes across top design projects in distinct categories.
- Discover active designers and studios producing popular visual work.
- Aggregate project preview images and links for creative moodboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/shots" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Serves as the design work search term in shots queries, or as the fallback designer category in search queries when category is omitted. Can be left empty when only browsing the designer directory. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `query` | string | No | Alias for search terms in shots actions. The keyword parameter takes precedence and remains required; this field is not used for category selection in designer directory searches. |
| `sort` | string | No | Sorts design work lists in shots actions; allowed values are popular, newest, and most_viewed. When passed to profile actions, this parameter has no verified sorting effect on user objects and should not be relied upon. |
| `limit` | integer | No | Rows to return, 1 to 60 (default 24). Billed per block of 24 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shots",
  "count": 24,
  "next_page_token": "pt1.4U9qRcr7orHkyuTk0lLr1MlRvsZmht7uFaseIsLCae5-e4cKD-lr5u9Y6KBCi4qtsEBXMI19zIQzwklly64UqU1ufyaXU5isFBI1e43Aoj8pKyOF8wBUI-bL-3vCos2qZCicebBOrVjoRnTipr4_YiaUT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dribbble",
  "results": [
    {
      "author_name": "Wells Collins Studio",
      "author_url": "https://dribbble.com/wellscollins",
      "image_url": "https://cdn.dribbble.com/userupload/47676851/file/145208b9de1e816e21f55f82863ff5df.jpg?resize=400x0",
      "is_animated": false,
      "is_pro": true,
      "like_count": 80,
      "platform": "dribbble",
      "shot_id": "27361617",
      "tags": [
        "coffee"
      ],
      "title": "The Wager Coffee Shop Identity",
      "url": "https://dribbble.com/shots/27361617-The-Wager-Coffee-Shop-Identity",
      "view_count": 21200,
      "view_count_display": "21.2k"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shot_id` | Unique identifier for the design shot. |
| `results[].title` | Title of the design work. |
| `results[].author_name` | Display name of the designer or team who posted the shot. |
| `results[].author_url` | Web address of the designer or team profile. |
| `results[].image_url` | Direct URL linking to the shot image preview. |
| `results[].like_count` | Total count of likes received by the shot. |
| `results[].view_count` | Total number of views accumulated by the shot. |
| `results[].tags[]` | Keyword labels and categories assigned to the project. |
| `next_page_token` | Pagination token used to retrieve the next set of results. |

### Notes

- Provide the next_page_token string into page_token to fetch subsequent pages without changing other parameters.
- Results can be ordered using the sort parameter with values popular, newest, or most_viewed.
- The limit parameter controls the number of results returned, ranging between 1 and 60 with a default of 24.

### Pricing

$0.002084 per block of 24 rows: the default 24 rows cost $0.002084, up to 60 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/shots.json`](../../../catalog/models/dribbble/shots.json) · Store page: https://www.sandbase.ai/model/dribbble/shots
