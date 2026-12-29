# Google Ads Advertiser Search API: pricing, parameters and code examples

`google/ads-transparency-advertiser-search` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fads-transparency-advertiser-search#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

Search the Google Ads Transparency Center by company name or keyword. Returns matching advertiser identifiers, entity names, regions, and estimated ad counts.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-advertiser-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fads-transparency-advertiser-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/ads-transparency-advertiser-search", "query": "lululemon"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/ads-transparency-advertiser-search', {'query': 'lululemon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/ads-transparency-advertiser-search", {
  "query": "lululemon"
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
	result, err := c.Run(ctx, "google/ads-transparency-advertiser-search", sandbase.Params{
		"query": "lululemon",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/ads-transparency-advertiser-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Advertiser name or keyword to search for (e.g. "lululemon").  |
| `region` | string |  | Two-letter country code to scope results (e.g. "AU", "CA"). Defaults to US.  |

## Details

This API looks up advertisers in the Google Ads Transparency Center using a keyword query. It returns advertiser account identifiers, legal entity names, geographic regions, and estimated ad counts. Queries require a search term and accept an optional two-letter country code to narrow results.

### Use cases

- Find unique advertiser IDs for competitors across specific countries.
- Check whether a company actively runs ad campaigns in a selected geographic market.
- Estimate ad campaign volume for prospective business accounts.
- Identify international subsidiaries managing advertising accounts under a parent brand.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/ads-transparency-advertiser-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "lululemon"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Advertiser name or keyword to search for (e.g. "lululemon"). |
| `region` | string | No | Two-letter country code to scope results (e.g. "AU", "CA"). Defaults to US. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "advertisers": [
      {
        "adsEstimate": 5,
        "advertiserId": "AR01382517811867287553",
        "name": "lululemon HK Limited",
        "region": "HK"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the query returned matching advertiser records. |
| `data` | Parent container object for the search results. |
| `data.advertisers[]` | List of advertiser profiles matching the search criteria. |
| `data.advertisers[].adsEstimate` | Estimated total number of advertisements associated with the advertiser. |
| `data.advertisers[].advertiserId` | Unique alphanumeric identifier assigned to the advertiser. |
| `data.advertisers[].name` | Registered name of the advertiser or business entity. |
| `data.advertisers[].region` | Two-letter country code representing the advertiser's registered territory. |

### Notes

- The region parameter requires a two-letter ISO country code and defaults to US when omitted.
- The adsEstimate value represents an approximation rather than an exact ad count.
- When no advertisers match the query, found returns false and the advertisers list is empty.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0012 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/ads-transparency-advertiser-search.json`](../../../catalog/models/google/ads-transparency-advertiser-search.json) · Store page: https://www.sandbase.ai/model/google/ads-transparency-advertiser-search
