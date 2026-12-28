# Dribbble Designer Search API: pricing, parameters and code examples

`dribbble/search` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fsearch#inspect)

**Price:** $0.002084–$0.008336 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Dribbble for designers and creative agencies using keywords, locations, categories, and budget criteria.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=30 | 0.002084 |
| limit=100 | 0.008336 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/search', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/search", {});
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
	result, err := c.Run(ctx, "dribbble/search", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. default `30`; range 1–100 |
| `keyword` | string |  | Serves as the design work search term in shots queries, or as the fallback designer category in search queries when category is omitted. Can be left empty when only browsing the designer directory.  |
| `category` | string |  | Filters designer search queries by a single professional category: animation, branding, illustration, mobile, print, product-design, typography, or web-design. Overrides category input passed in keyword; does not…  |
| `location` | string |  | Free-form text string filtering designers by location, such as "New York", "San Francisco, CA", or "London". Omitting this parameter disables location filtering. Does not represent service delivery areas or time zones.  |
| `pro_only` | string |  | Boolean flag filtering for Dribbble PRO designers when set to true, or leaving account type unrestricted when set to false. Must be passed as a JSON boolean, not a string ("false"). PRO status does not constitute a…  |
| `min_budget` | integer |  | Filters designers by minimum project budget in USD using integers from 0 to 10000, where 0 sets no lower limit. Represents designer preferences rather than API execution costs or confirmed project quotes.  |
| `min_rating` | string |  | Filters designers by minimum rating threshold in designer searches. Allowed values are option strings: any (unrestricted), 1, 2, 3, or 4 (representing the selected star rating and above). Expects exact option strings,…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Dribbble designer profiles matching specified search filters, providing details on location, ratings, skills, and completed project counts. Callers can filter results by design category, free-form keyword, geographic location, budget minimums, and Pro membership status. Each response includes pagination metadata to step through subsequent result pages.

### Use cases

- Find freelance illustrators or animators located in a specific metropolitan area.
- Filter design agencies by customer rating thresholds and completed project volume.
- Identify designers who specialize in mobile and web design within specified project budgets.
- Compile candidate directories of active Dribbble Pro members for talent sourcing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Filters designer search queries by a single professional category: animation, branding, illustration, mobile, print, product-design, typography, or web-design. Overrides category input passed in keyword; does not represent arbitrary work tags. |
| `keyword` | string | No | Serves as the design work search term in shots queries, or as the fallback designer category in search queries when category is omitted. Can be left empty when only browsing the designer directory. |
| `location` | string | No | Free-form text string filtering designers by location, such as "New York", "San Francisco, CA", or "London". Omitting this parameter disables location filtering. Does not represent service delivery areas or time zones. |
| `min_budget` | integer | No | Filters designers by minimum project budget in USD using integers from 0 to 10000, where 0 sets no lower limit. Represents designer preferences rather than API execution costs or confirmed project quotes. |
| `min_rating` | string | No | Filters designers by minimum rating threshold in designer searches. Allowed values are option strings: any (unrestricted), 1, 2, 3, or 4 (representing the selected star rating and above). Expects exact option strings, not arbitrary decimal numbers like 4.5 or shot likes. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `pro_only` | string | No | Boolean flag filtering for Dribbble PRO designers when set to true, or leaving account type unrestricted when set to false. Must be passed as a JSON boolean, not a string ("false"). PRO status does not constitute a formal quality certification. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 30,
  "next_page_token": "pt1.-c3AXKGcdzm0holiWBWZR0lNybTerMUK-JfpGLdKUE4DlllWmS7oKKaj0yMix3b2o5_5EDW1kbXQXQfMN7YHO-jGRvGV_YPEgh1vzwLRoFAfUVotlTr7NjhhmkZ7SdMET_lF3in-V2y5R3RhrjaCwMDYL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dribbble",
  "results": [
    {
      "avatar_url": "https://cdn.dribbble.com/users/466659/avatars/normal/4e6b9d4db149e0da0376ead046699a2d?1796040717",
      "is_pro": true,
      "location": "Warsaw, Poland",
      "name": "HALO LAB",
      "platform": "dribbble",
      "projects_completed": 161,
      "rating": 4.9,
      "rating_scale": 5,
      "response_time": "Responds in about 1 hour",
      "review_count": 158,
      "services_count": 15,
      "skills": [
        "visual identity"
      ],
      "starting_price": "From $3,000/project",
      "url": "https://dribbble.com/halolab",
      "user_id": "466659",
      "username": "halolab"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of designer profiles returned in the current response page. |
| `next_page_token` | Cursor token to supply in subsequent requests to retrieve the next page of results. |
| `results[].user_id` | Unique numerical identifier for the Dribbble user account. |
| `results[].username` | Account handle that forms the user's profile URL on Dribbble. |
| `results[].name` | Display name of the designer or agency. |
| `results[].is_pro` | Indicates whether the account maintains active Dribbble Pro status. |
| `results[].location` | Geographic location string provided on the designer's profile. |
| `results[].rating` | Average client review score on a five-point scale. |
| `results[].projects_completed` | Total count of finished projects listed on the profile. |
| `results[].skills[]` | Design competencies and service tags listed by the designer. |

### Notes

- The category parameter accepts only predefined values: animation, branding, illustration, mobile, print, product-design, typography, or web-design.
- Supply the next_page_token value into the page_token parameter with all other parameters unchanged to retrieve consecutive pages.
- The min_rating filter accepts exact string values of any, 1, 2, 3, or 4 rather than decimal numbers.
- The limit parameter accepts integer values from 1 to 100, defaulting to 30.

### Pricing

$0.002084 per block of 30 rows: the default 30 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/search.json`](../../../catalog/models/dribbble/search.json) · Store page: https://www.sandbase.ai/model/dribbble/search
