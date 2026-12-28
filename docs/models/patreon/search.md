# Patreon Profile Search API: pricing, parameters and code examples

`patreon/search` · data API · Patreon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/patreon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=patreon%2Fsearch#inspect)

**Price:** $0.036–$0.108 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Patreon profiles by keyword to retrieve public account metadata, patron totals, and post counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.036 |
| limit=20 | 0.036 |
| limit=50 | 0.108 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patreon/search", "keyword": "watercolor"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('patreon/search', {'keyword': 'watercolor'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("patreon/search", {
  "keyword": "watercolor"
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
	result, err := c.Run(ctx, "patreon/search", sandbase.Params{
		"keyword": "watercolor",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/patreon/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies creator search terms for the search action. Queries creator landing profile pages rather than full-text post contents behind paywalls.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns a list of Patreon accounts matching a query term. It searches landing pages rather than subscriber-only post contents. Each match includes profile links, taglines, patron counts, and activity metrics.

### Use cases

- Identify top-performing accounts within specific niches like digital art or podcasting.
- Monitor competitor patron counts and total post volume over time.
- Discover potential account partners for brand sponsorships and outreach.
- Aggregate public profile links and vanity handles for directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/patreon/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "watercolor"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies creator search terms for the search action. Queries creator landing profile pages rather than full-text post contents behind paywalls. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.fdzMMImwPtOYsLeoPnx7uLH8xClOX61s2PYq5qVo6P7OmfXQeT61lKvuNmlLyFe1ATX5s5W9-Mk2ai3-VaQ8HfgoYYnbnjbNR7Osmcis0zVZYUq1_xD9AUSMDyKzXRTcxOYyEBPmCPzXVBeS8Ebl4blOV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "patreon",
  "results": [
    {
      "avatar_url": "https://c10.patreonusercontent.com/4/patreon-media/p/campaign/6118321/1d60ed2a68d743b0acef88b0d989782c/eyJ3Ijo2MjB9/3.jpg?token-hash=4xPnGKTwP5QjPIZR3V6PEFxJ...",
      "name": "Anna Bucciarelli",
      "patron_count": 19214,
      "platform": "patreon",
      "post_count": 403,
      "published_at": "2021-05-30T05:19:43+00:00",
      "tagline": "creating watercolor tutorials",
      "url": "https://www.patreon.com/AnnaBucciarelli",
      "vanity": "AnnaBucciarelli"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of results returned in the current page. |
| `next_page_token` | Cursor string used to retrieve the subsequent page of results. |
| `results[].name` | Public display name of the account or campaign. |
| `results[].patron_count` | Number of active subscribers supporting the account, if publicly visible. |
| `results[].post_count` | Total number of posts on the account page. |
| `results[].published_at` | Timestamp indicating when the campaign went live, which may be absent on some profiles. |
| `results[].tagline` | Short summary or headline displayed on the profile. |
| `results[].url` | Full web address of the Patreon page. |
| `results[].vanity` | Custom URL handle for the account page. |

### Notes

- The keyword parameter matches against landing page text rather than subscriber-only post content.
- Results paginate via page_token, which remains valid for 24 hours.
- The limit parameter accepts integers from 1 to 50, defaulting to 20.
- The published_at timestamp and patron_count fields may be omitted when not publicly displayed.

### Pricing

$0.036 per block of 20 rows: the default 20 rows cost $0.036, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/patreon/search.json`](../../../catalog/models/patreon/search.json) · Store page: https://www.sandbase.ai/model/patreon/search
