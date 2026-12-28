# Zillow Real Estate Agents API: pricing, parameters and code examples

`zillow/agents` · data API · Zillow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zillow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zillow%2Fagents#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search real estate agents on Zillow by state abbreviation, with optional filters for city, brokerage, and rating. Returns agent profiles, contact details, review counts, and office locations.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zillow%2Fagents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zillow%2Fagents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zillow/agents", "keyword": "TX"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zillow/agents', {'keyword': 'TX'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zillow/agents", {
  "keyword": "TX"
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
	result, err := c.Run(ctx, "zillow/agents", sandbase.Params{
		"keyword": "TX",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zillow/agents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | Filters agent results by city. Keep it consistent with the state supplied in keyword.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | A city, region, or ZIP-code location for search. In agents, it instead represents a US state abbreviation such as TX; it is not an agent-name query.  |
| `brokerage` | string |  | Filters agent results by a brokerage-name substring. It is not a property construction or home-type filter.  |
| `min_rating` | integer |  | The minimum average rating for agents, as an integer from 0 to 5. When set, unrated professionals are excluded. It applies only to the agent category. Decimals round down.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Zillow agent profiles for a specified US state. Users can narrow results using city names, brokerage keywords, and minimum average star ratings. Each entry includes the agent's name, phone number, address, rating, review count, and profile URL.

### Use cases

- Finding top-rated real estate professionals in a target city or state.
- Verifying agent contact details and brokerage affiliations for local directories.
- Comparing review volumes and ratings across different real estate firms.
- Identifying top-performing agents for partnership outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zillow/agents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "TX"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | A city, region, or ZIP-code location for search. In agents, it instead represents a US state abbreviation such as TX; it is not an agent-name query. |
| `brokerage` | string | No | Filters agent results by a brokerage-name substring. It is not a property construction or home-type filter. |
| `city` | string | No | Filters agent results by city. Keep it consistent with the state supplied in keyword. |
| `min_rating` | integer | No | The minimum average rating for agents, as an integer from 0 to 5. When set, unrated professionals are excluded. It applies only to the agent category. Decimals round down. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "agents",
  "count": 20,
  "next_page_token": "pt1._1KRMIi9oVjk35avf19WEGCmrqPy3sSMf_F834WG0z2WtQGmkBuDGjPVb_zKxDKNbZ5gp5ItoId-94WNRCktEUvKK9Bneh-Oy6ig0M-mmkYhRY8U6pKNPZfW7r2IDrAoVhhma7GQlBlLehSASrm-8KDUJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zillow",
  "results": [
    {
      "address": "3620 The Star Blvd., Suite 1205",
      "avatar_url": "https://photos.zillowstatic.com/fp/1ad27fdf65f1d176e92b6697e15a8369-h_l.jpg",
      "business_name": "Monument Realty At The Star",
      "city": "Frisco",
      "id": "X1-ZU1173cnok81atl_4aijn",
      "is_top_agent": true,
      "name": "Monument Realty",
      "phone": "(214) 271-4759",
      "platform": "zillow",
      "postal_code": "75034",
      "rating": 5,
      "rating_scale": 5,
      "review_count": 4186,
      "state": "TX",
      "types": [
        "consumer"
      ],
      "url": "https://www.zillow.com/profile/Monument%20Realty%20Star"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Full name of the agent or real estate group. |
| `results[].business_name` | Name of the brokerage or real estate team. |
| `results[].phone` | Direct or office contact phone number for the agent. |
| `results[].rating` | Average review score on a five-point scale. |
| `results[].review_count` | Total number of client reviews submitted for the agent. |
| `results[].is_top_agent` | Boolean flag indicating whether the professional has a top agent status. |
| `results[].city` | City where the agent or office is located. |
| `results[].url` | Web link to the agent's Zillow profile page. |
| `next_page_token` | Cursor string used to retrieve the subsequent page of results. |

### Notes

- The keyword parameter requires a two-letter US state abbreviation instead of an agent name or address.
- Pass the next_page_token value into subsequent requests with identical parameters to retrieve the next set of results.
- Results can be limited between 1 and 200 items per request, defaulting to 20.
- Setting min_rating accepts integers from 0 to 5 and excludes unrated professionals from the output.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zillow/agents.json`](../../../catalog/models/zillow/agents.json) · Store page: https://www.sandbase.ai/model/zillow/agents
