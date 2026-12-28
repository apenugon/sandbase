# Substack Creator Notes API: pricing, parameters and code examples

`substack/notes` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fnotes#inspect)

**Price:** $0.002084–$0.016672 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List short-form notes and restacks for a specific Substack creator using their username or profile URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=25 | 0.002084 |
| limit=200 | 0.016672 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 25) * 1.0)) / 25.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fnotes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fnotes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/notes", "username": "astralcodexten"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/notes', {'username': 'astralcodexten'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/notes", {
  "username": "astralcodexten"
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
	result, err := c.Run(ctx, "substack/notes", sandbase.Params{
		"username": "astralcodexten",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/notes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 25). Billed per block of 25 rows. default `25`; range 1–200 |
| `username` | string | yes | Specifies the target creator handle for profile or notes, accepted as a plain handle (with optional @ prefix) or a full substack.com/@user link. The notes action fetches short creator changes rather than long-form…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns short-form notes and restacked items associated with a Substack profile. It requires a creator handle or profile link, with optional controls for result limits and pagination. The response includes timestamps, note IDs, author details, and referenced post links.

### Use cases

- Track short-form posts and shared commentary from target newsletter authors.
- Collect restacked post links to analyze content recommendations across creators.
- Monitor author activity timestamps to measure posting frequency.
- Archive public notes from a creator feed into an external database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/notes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "astralcodexten"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the target creator handle for profile or notes, accepted as a plain handle (with optional @ prefix) or a full substack.com/@user link. The notes action fetches short creator changes rather than long-form publication posts. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 25). Billed per block of 25 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "notes",
  "count": 25,
  "next_page_token": "pt1.0dxmi1JKKGCWRD9KpogzFvW74dF2f_IMHgEto4j6OzRxH_AYynpgY2w5WGdqS-XUXE1MDHg_V2tYFfqF4jKbEVqjuMtd1xcLNTDDjaUy2YrBVocnMJFagXV8jxW-YCthAGF1V1m9QBUXmjRA1EAGKamTE...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "substack",
  "results": [
    {
      "author_name": "Scott Alexander",
      "author_username": "astralcodexten",
      "id": "p-230721394",
      "kind": "restack",
      "platform": "substack",
      "posted_at": "2026-12-24T20:48:59.010000+00:00",
      "restacked_post": {
        "title": "What Child Is This",
        "url": "https://www.astralcodexten.com/p/what-child-is-this"
      }
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of items returned in the current response. |
| `next_page_token` | Cursor string used to retrieve the next page of results. |
| `pagination.has_more` | Boolean flag indicating whether additional pages exist. |
| `results[].id` | Unique identifier for the note or restack item. |
| `results[].author_username` | Handle of the user who posted the note. |
| `results[].kind` | Classification of the entry, such as a restack. |
| `results[].posted_at` | Timestamp showing when the item was posted, in ISO 8601 format. |
| `results[].restacked_post.title` | Headline of the referenced post attached to a restack. |
| `results[].restacked_post.url` | Direct link to the referenced post. |

### Notes

- Accepts handles as a plain username, with an optional leading '@', or as a full profile URL.
- The limit parameter accepts values from 1 to 200, defaulting to 25 items per request.
- Pass the next_page_token value into subsequent requests without modifying other parameters to fetch more results.

### Pricing

$0.002084 per block of 25 rows: the default 25 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/notes.json`](../../../catalog/models/substack/notes.json) · Store page: https://www.sandbase.ai/model/substack/notes
