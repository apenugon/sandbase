# Google Ads Transparency Advertiser Details API: pricing, parameters and code examples

`google/ads-transparency-advertiser-detail` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-advertiser-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up full profile details, verification status, and annual ad volume estimates for an advertiser on Google's Ads Transparency Center using an advertiser ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-advertiser-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-advertiser-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-advertiser-detail", "advertiser_id": "AR16735076323512287233"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-advertiser-detail', {'advertiser_id': 'AR16735076323512287233'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-advertiser-detail", {
  "advertiser_id": "AR16735076323512287233"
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
	result, err := c.Run(ctx, "google/ads-transparency-advertiser-detail", sandbase.Params{
		"advertiser_id": "AR16735076323512287233",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-advertiser-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `advertiser_id` | string | yes | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge.  |

## Details

This endpoint returns comprehensive metadata for an advertiser profile in the Google Ads Transparency Center. It outputs legal naming, verification status, D-U-N-S numbers, and estimated annual ad counts. Requests require a Google advertiser identifier starting with 'AR' or a direct transparency profile link.

### Use cases

- Verify corporate legal entities running advertising campaigns on Google platforms.
- Benchmark competitor ad volume and activity levels over the preceding year.
- Map corporate structures by inspecting connected D-U-N-S numbers and related account IDs.
- Check whether an advertiser holds verified status or runs political campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-advertiser-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advertiser_id": "AR16735076323512287233"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advertiser_id` | string | Yes | An advertiser ID starting with AR, such as AR16735076323512287233 (the advertiser_id on ads and advertiser_search rows), or a Transparency Center advertiser link. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "advertiser_detail",
  "platform": "google_ads_transparency",
  "results": {
    "ad_count_max": 9000,
    "ad_count_min": 8000,
    "advertiser_id": "AR16735076323512287233",
    "advertiser_name": "Nike, Inc.",
    "collected_at": "2026-12-27T14:50:52+00:00",
    "country_code": "US",
    "disclosed_name": "Nike, Inc.",
    "disclosed_name_type": "legal_name",
    "disclosure_country_code": "US",
    "duns_number": "50957364",
    "is_political": false,
    "is_verified": true,
    "legal_name": "Nike, Inc.",
    "name_history": [],
    "platform": "google_ads_transparency",
    "related_advertiser_count": 0,
    "related_advertiser_ids": [],
    "report_types": [
      "all"
    ],
    "url": "https://adstransparency.google.com/advertiser/AR16735076323512287233"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.advertiser_id` | The unique advertiser identifier starting with AR. |
| `results.advertiser_name` | The public display name of the advertiser on Google. |
| `results.legal_name` | The registered corporate legal name disclosed for transparency compliance. |
| `results.is_verified` | A boolean indicating whether Google has verified the advertiser's identity. |
| `results.is_political` | A boolean indicating whether the profile has registered to run political advertising. |
| `results.ad_count_min` | The platform's lower estimate of ads served by this account over the last year. |
| `results.ad_count_max` | The platform's upper estimate of ads served by this account over the last year. |
| `results.duns_number` | The Data Universal Numbering System identifier associated with the legal entity. |
| `results.url` | The direct public profile link on the Google Ads Transparency Center. |

### Notes

- The advertiser_id must start with AR or be provided as a valid Ads Transparency Center URL.
- Any unrecognized advertiser identifier format is rejected immediately.
- An advertiser that cannot be located returns an empty result object.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-advertiser-detail.json`](../../../catalog/models/google/ads-transparency-advertiser-detail.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-advertiser-detail
