# Baidu Maps Place Details API: pricing, parameters and code examples

`baidu-maps/place-detail` · data API · Baidu Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=baidu-maps%2Fplace-detail#inspect)

**Price:** $0.014125 per run in this example (actual price may vary) · **Modes:** sync

Get detailed information about a single place on Baidu Maps using its 24-character identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014125 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014125)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=baidu-maps%2Fplace-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=baidu-maps%2Fplace-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-maps/place-detail", "place_id": "3d23d6ea66a11855c17da23a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('baidu-maps/place-detail', {'place_id': '3d23d6ea66a11855c17da23a'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("baidu-maps/place-detail", {
  "place_id": "3d23d6ea66a11855c17da23a"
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
	result, err := c.Run(ctx, "baidu-maps/place-detail", sandbase.Params{
		"place_id": "3d23d6ea66a11855c17da23a",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/baidu-maps/place-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `place_id` | string | yes | The 24-character place_id returned by search, or a map.baidu.com link of the place.  |

## Details

This endpoint returns comprehensive profile data for a Baidu Maps venue, including its name, address, category, phone number, opening hours, photos, and dual coordinate systems. It also includes up to 10 recent public user reviews. Requests require either a valid 24-character place ID or a direct Baidu Maps link.

### Use cases

- Verify business contact numbers and operating schedules for local directory services.
- Extract location coordinates in both GCJ-02 and BD-09 formats for spatial analysis.
- Collect recent customer reviews to assess service quality at specific venues.
- Enrich travel apps with photos and categorization for points of interest across China.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/baidu-maps/place-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "3d23d6ea66a11855c17da23a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `place_id` | string | Yes | The 24-character place_id returned by search, or a map.baidu.com link of the place. |

### Notes

- Accepts either a 24-character place ID string or a full map.baidu.com URL.
- Includes coordinates in both GCJ-02 and BD-09 spatial reference systems.
- Limits review data to a maximum of 10 recent public reviews.

### Pricing

$0.014125 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/baidu-maps/place-detail.json`](../../../catalog/models/baidu-maps/place-detail.json) · Store page: https://www.sandbase.ai/model/baidu-maps/place-detail
