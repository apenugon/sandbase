# Behance User Search API: pricing, parameters and code examples

`behance/search` · data API · Behance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/behance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=behance%2Fsearch#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Behance users and artist profiles using keywords matching names or design specialties. Returns profile summaries with follower counts, locations, and hiring availability.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=behance%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=behance%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "behance/search", "keyword": "Alex"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('behance/search', {'keyword': 'Alex'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("behance/search", {
  "keyword": "Alex"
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
	result, err := c.Run(ctx, "behance/search", sandbase.Params{
		"keyword": "Alex",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/behance/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies search terms to query Behance creators or individuals by name or design focus. The search action returns matching user profiles rather than projects, creative works, or portfolio images.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Behance user profiles matching a specified search keyword. It provides user identifiers, profile URLs, follower metrics, location details, and hiring status for each matching account. To retrieve additional pages of results, pass the returned token into subsequent requests.

### Use cases

- Identify freelance designers available for hire in specific geographic regions.
- Discover popular artists in a niche by filtering search results by follower counts and appreciations.
- Verify Behance user handles and profile links for existing portfolio records.
- Build a directory of design professionals across various artistic disciplines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/behance/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Alex"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search terms to query Behance creators or individuals by name or design focus. The search action returns matching user profiles rather than projects, creative works, or portfolio images. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.cpwF03q8SGR-M0u5yAPmtT1HuphNHDrGjMtcQ56ql-4etCAkf5RRHrW5ZA5sk_kEnH13kKn_DMf_dDWg2lWQnQXpmXvIABBdhMDn57jU9vSnoAbVJdQ-D8AVobDNwX5hU4HLd3QoLw6wEhWtH6GV7C5j_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "behance",
  "results": [
    {
      "appreciation_count": 0,
      "available_for_hire": false,
      "avatar_url": "https://pps.services.adobe.com/api/profile/image/default/bb99dbb8-eab4-438d-ab41-f2f9f1b8ead3/276",
      "company": "",
      "country": "Israel",
      "follower_count": 0,
      "location": "Nesher, Israel",
      "name": "alex ringer",
      "platform": "behance",
      "url": "https://www.behance.net/al_ex",
      "user_id": 5831829,
      "username": "al_ex",
      "view_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].user_id` | Unique numeric identifier for the Behance user account. |
| `results[].username` | Handle associated with the user profile on Behance. |
| `results[].name` | Display name of the user or organization. |
| `results[].available_for_hire` | Boolean indicator showing whether the user is open to work opportunities. |
| `results[].follower_count` | Total number of users following this profile. |
| `results[].location` | Geographic location text displayed on the user profile. |
| `results[].url` | Web link to the user's public Behance profile. |
| `next_page_token` | Cursor string used to fetch the subsequent page of search results. |

### Notes

- The keyword parameter queries user names and profiles, not individual project titles or portfolio images.
- Pagination uses next_page_token, which remains valid for 24 hours.
- The limit parameter accepts integer values from 1 to 100, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/behance/search.json`](../../../catalog/models/behance/search.json) · Store page: https://www.sandbase.ai/model/behance/search
