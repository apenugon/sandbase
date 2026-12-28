# Quora Profile Search API: pricing, parameters and code examples

`quora/profiles` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Fprofiles#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Quora user profiles by keyword to retrieve account details, credentials, and follower counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fprofiles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fprofiles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/profiles", "keyword": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/profiles', {'keyword': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/profiles", {
  "keyword": "programming"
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
	result, err := c.Run(ctx, "quora/profiles", sandbase.Params{
		"keyword": "programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/quora/profiles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint searches Quora for user profiles matching a specified keyword. It returns profile metadata including names, user IDs, credentials, follower counts, and direct profile URLs. Queries require a search keyword and support optional pagination and result limits.

### Use cases

- Find subject matter experts and contributors across specific topics on Quora.
- Discover brand or competitor accounts operating on Quora.
- Identify active community members for outreach based on public follower numbers.
- Collect Quora user IDs and profile URLs for audience analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/profiles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL. |
| `date_range` | string | No | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and past_year_last_12_months. Right now windows shorter than a year, and any window on questions, can't be fetched: the call returns an error at once and isn't charged, so call again without it. Setting this parameter overrides any legacy time_filter values. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profiles",
  "count": 20,
  "next_page_token": "pt1.HqxRdcWUMOem1Y-o6-KQiQKQxf-Cst4LLFmvhQaK-ZiDWK3qTR2c1deXUtSt0QiA8O5m1n4cBxicvTidkUhdVmNyNlDCnpL1mpw9K1Pexrd_SYq9ZvHgY4uOLSobRN-cq99MlnwjpJd-aDVNtFBusRtbH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "avatar_url": "https://qph.cf2.quoracdn.net/main-thumb-2813660781-200-mycmgdmxwdwyffgrkpublydmnolqkgti.jpeg",
      "credential": "Manager at Unicity (2013-present)",
      "follower_count": 1069,
      "name": "PRITI ONLINE UPDATE PROGRAM",
      "platform": "quora",
      "type": "profile",
      "url": "https://www.quora.com/profile/PRITI-ONLINE-UPDATE-PROGRAM",
      "user_id": 2813660781
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of profile records returned in the current response. |
| `next_page_token` | Opaque token string passed to retrieve the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional result pages remain. |
| `results[].user_id` | Unique numeric identifier assigned to the Quora user. |
| `results[].name` | Display name of the user or organization. |
| `results[].credential` | Primary bio or affiliation text shown on the user's profile. |
| `results[].follower_count` | Total count of Quora users following this account. |
| `results[].url` | Direct link to the user profile on Quora. |
| `results[].avatar_url` | URL pointing to the user's profile image. |

### Notes

- The search requires a keyword; direct profile URLs cannot be looked up through this parameter.
- Pagination uses the next_page_token from the prior response, which remains valid for 24 hours.
- Results can be restricted with the limit parameter between 1 and 200, defaulting to 20.
- Date filter windows shorter than one year return an immediate error and should be omitted.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/profiles.json`](../../../catalog/models/quora/profiles.json) · Store page: https://www.sandbase.ai/model/quora/profiles
