# Pinterest Ad Details API: pricing, parameters and code examples

`pinterest/ad-detail` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fad-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve targeting criteria, estimated reach, and creative metadata for a specific Pinterest advertisement using its numeric ad ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fad-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fad-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/ad-detail", "ad_id": "4598808636507155712"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/ad-detail', {'ad_id': '4598808636507155712'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/ad-detail", {
  "ad_id": "4598808636507155712"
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
	result, err := c.Run(ctx, "pinterest/ad-detail", sandbase.Params{
		"ad_id": "4598808636507155712",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/ad-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ad_id` | string | yes | The id of an ads row (a numeric string).  |

## Details

This endpoint returns detailed metadata for a Pinterest ad, including advertiser identity, creative assets, and targeting demographics. It requires a valid numeric ad identifier. The response provides geographic reach estimates, target age brackets, and gender targeting criteria.

### Use cases

- Analyze competitor ad targeting criteria including target countries and age groups on Pinterest.
- Monitor estimated reach ranges for commercial campaigns operating across EU territories.
- Verify advertiser names and creative assets for brand compliance reviews.
- Archive ad metadata and snapshot timestamps for advertising intelligence databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/ad-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ad_id": "4598808636507155712"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ad_id` | string | Yes | The id of an ads row (a numeric string). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ad_detail",
  "platform": "pinterest",
  "results": {
    "advertiser_names": [
      "Glided - Premium Handyhüllen"
    ],
    "age_buckets": [
      "18+"
    ],
    "collected_at": "2026-12-27T18:15:35+00:00",
    "countries": [
      "Germany"
    ],
    "genders": [
      "UNSPECIFIED"
    ],
    "has_excluded_locations": false,
    "has_keywords": false,
    "has_negative_keywords": false,
    "id": "4598808636507155712",
    "image_url": "https://i.pinimg.com/474x/97/1f/25/971f25dced9e233e4e730a4b0957129f.jpg",
    "is_commercial": true,
    "is_local_inventory": false,
    "platform": "pinterest",
    "reach_by_country": {
      "Germany": "0 - 10000"
    },
    "reach_eu_label": "0 - 10000",
    "title": "Purple Water - iPhone 14 Plus Handyhülle - Tough case"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the advertisement. |
| `results.title` | The title or headline displayed on the ad creative. |
| `results.advertiser_names[]` | Names of advertisers associated with the promotion. |
| `results.age_buckets[]` | Target age demographics designated for the ad. |
| `results.countries[]` | Target countries where the ad is distributed. |
| `results.genders[]` | Target gender segments selected for the campaign. |
| `results.image_url` | Direct URL pointing to the creative image. |
| `results.reach_by_country` | Estimated reach ranges mapped by target country. |
| `results.collected_at` | ISO 8601 timestamp indicating when the ad record was retrieved. |

### Notes

- The `ad_id` parameter must be supplied as a numeric string.
- Reach figures are provided as estimated range intervals rather than exact counts.
- Targeting arrays such as `countries` and `genders` vary depending on the advertiser's campaign configuration.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/ad-detail.json`](../../../catalog/models/pinterest/ad-detail.json) · Store page: https://www.sandbase.ai/model/pinterest/ad-detail
