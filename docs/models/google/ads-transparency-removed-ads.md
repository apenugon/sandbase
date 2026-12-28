# Google Ads Transparency Policy Violations API: pricing, parameters and code examples

`google/ads-transparency-removed-ads` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-removed-ads#inspect)

**Price:** $0.118791 per run in this example (actual price may vary) · **Modes:** sync

List ads taken down by Google for violating advertising policies, ordered from newest to oldest. Provide an optional page token to navigate across pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.118791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.118791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-removed-ads#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-removed-ads#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-removed-ads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-removed-ads', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-removed-ads", {});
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
	result, err := c.Run(ctx, "google/ads-transparency-removed-ads", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-removed-ads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves ads taken down by Google for ad policy infractions, ordered with the most recent enforcement actions first. It provides ad identifiers, active dates, direct URLs, and specific policy violation details including enforcement methods and geographic targets. Requests accept an optional page token to retrieve subsequent batches of up to 100 records.

### Use cases

- Track common advertising policy violations across digital marketing campaigns.
- Analyze whether ad enforcements rely on automated detection or human review.
- Identify geographic regions targeted by campaigns that triggered policy infractions.
- Monitor the duration policy-violating ad creatives remained active prior to enforcement.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-removed-ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "removed_ads",
  "count": 100,
  "next_page_token": "pt1.P8FoAUnK6RJ7nbORnNSdOY_jub03jjc0eic95bDuFnUjQGLEhhK9ArnJGFvFcT-A98BIj-YIJF2UyHg8IYh8Q4WJmvhiQupiXcBBhTx6O_mluJp1bLp9xh0DjSQ6qLdZ-aEaqLDHYS9KbGS-4Ggzvmkgm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "google_ads_transparency",
  "results": [
    {
      "ad_id": "CR02106222455533076481",
      "collected_at": "2026-12-27T14:50:59+00:00",
      "first_shown_at": "2025-11-04T08:00:00+00:00",
      "last_shown_at": "2026-11-06T08:00:00+00:00",
      "platform": "google_ads_transparency",
      "rank": 1,
      "removed_at": "2026-11-27T14:51:09+00:00",
      "url": "https://adstransparency.google.com/removed/creative/CR02106222455533076481",
      "violations": [
        {
          "country_codes": [],
          "decision_basis": "google_investigation",
          "enforcement": "automated",
          "geo_ids": [],
          "policy_code": "other_restricted_businesses",
          "policy_id": "12",
          "policy_name": "Other restricted businesses",
          "policy_type": "ads",
          "policy_url": "https://support.google.com/adspolicy/answer/6368711"
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].ad_id` | Unique identifier for the creative. |
| `results[].first_shown_at` | Timestamp when the ad was first displayed. |
| `results[].last_shown_at` | Timestamp when the ad was last displayed. |
| `results[].removed_at` | Timestamp when Google took down the ad for policy violations. |
| `results[].url` | URL to view the enforcement record on Google Ads Transparency Center. |
| `results[].violations[].policy_name` | Name of the specific Google advertising rule that was broken. |
| `results[].violations[].enforcement` | Detection method used for enforcement, such as automated or human-reviewed. |
| `results[].violations[].country_codes` | List of two-letter country codes where the violation applied. |
| `next_page_token` | Token used to retrieve the next page of results. |

### Notes

- The endpoint accepts an optional page_token parameter and returns up to 100 entries per response.
- To fetch the next batch, provide next_page_token as the page_token in the subsequent request.
- Responses do not include advertiser identities or ad creative media.

### Pricing

$0.118791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-removed-ads.json`](../../../catalog/models/google/ads-transparency-removed-ads.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-removed-ads
