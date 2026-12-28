# Google Ads Transparency Removed Ad Details API: pricing, parameters and code examples

`google/ads-transparency-removed-ad-detail` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-removed-ad-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up enforcement and targeting details for an ad taken down from Google Ads using its ad identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-removed-ad-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-removed-ad-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-removed-ad-detail", "ad_id": "CR12788668000362299393"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-removed-ad-detail', {'ad_id': 'CR12788668000362299393'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-removed-ad-detail", {
  "ad_id": "CR12788668000362299393"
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
	result, err := c.Run(ctx, "google/ads-transparency-removed-ad-detail", sandbase.Params{
		"ad_id": "CR12788668000362299393",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-removed-ad-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ad_id` | string | yes | An ad ID starting with CR, such as CR03239682681637699585 (the ad_id on ads and removed_ads rows), or a Transparency Center ad link. Other forms are rejected before any charge.  |

## Details

This endpoint returns detailed records for an ad taken down by Google Ads, including policy violations, geographic distribution, and targeting rules. It requires a Google Ads Transparency ad identifier beginning with CR or a direct Transparency Center link.

### Use cases

- Audit policy violations cited for ads taken down from Google networks.
- Verify the first and last active dates and geographical spread of prohibited ad creatives.
- Analyze demographic, geographic, and contextual targeting criteria used by non-compliant ads.
- Track enforcement methods such as automated detection versus human review across specific ad campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-removed-ad-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ad_id": "CR12788668000362299393"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ad_id` | string | Yes | An ad ID starting with CR, such as CR03239682681637699585 (the ad_id on ads and removed_ads rows), or a Transparency Center ad link. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "removed_ad_detail",
  "platform": "google_ads_transparency",
  "results": {
    "ad_id": "CR12788668000362299393",
    "collected_at": "2026-12-27T14:51:01+00:00",
    "eea_total": {
      "first_shown_date": "2026-11-13",
      "last_shown_date": "2026-11-13",
      "surfaces": []
    },
    "first_shown_at": "2026-11-13T08:00:00+00:00",
    "last_shown_at": "2026-11-13T08:00:00+00:00",
    "platform": "google_ads_transparency",
    "regions": [
      {
        "country_code": "ES",
        "first_shown_date": "2026-11-13",
        "full_name": "Spain",
        "geo_id": "2724",
        "last_shown_date": "2026-11-13",
        "name": "Spain",
        "surfaces": [],
        "type": "country"
      }
    ],
    "removed_at": "2026-11-13T15:54:02+00:00",
    "targeting": {
      "ages_excluded": [],
      "ages_included": [],
      "categories": [
        {
          "is_excluded": true,
          "is_included": true,
          "type": "demographics"
        }
      ],
      "genders_excluded": [],
      "genders_included": [],
      "locations_excluded": [],
      "locations_included": []
    },
    "url": "https://adstransparency.google.com/removed/creative/CR12788668000362299393",
    "violations": [
      {
        "country_codes": [],
        "decision_basis": "google_investigation",
        "enforcement": "human_reviewed",
        "geo_ids": [],
        "policy_code": "account_suspended",
        "policy_id": "1",
        "policy_name": "Account suspension",
        "policy_type": "account",
        "policy_url": "https://support.google.com/adspolicy/answer/2375414"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.ad_id` | Unique creative identifier for the ad. |
| `results.removed_at` | Timestamp indicating when the ad was taken down. |
| `results.first_shown_at` | Timestamp when the ad was first displayed to users. |
| `results.last_shown_at` | Timestamp when the ad was last displayed to users. |
| `results.regions[]` | List of geographic locations where the ad was displayed, including country codes and date ranges. |
| `results.targeting.categories[]` | Targeting categories applied to the ad, noting whether each category was included or excluded. |
| `results.violations[].policy_name` | Name of the Google advertising policy that was breached. |
| `results.violations[].enforcement` | Mechanism used to enforce the violation, such as automated detection or human review. |
| `results.violations[].policy_url` | Link to the official documentation for the violated advertising policy. |

### Notes

- The ad_id parameter must begin with CR or provide a valid Google Ads Transparency Center link.
- Requests with invalid ad identifier formats fail validation.
- If an ad identifier cannot be found, the response returns empty results.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-removed-ad-detail.json`](../../../catalog/models/google/ads-transparency-removed-ad-detail.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-removed-ad-detail
