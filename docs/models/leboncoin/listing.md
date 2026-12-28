# Leboncoin Listing API: pricing, parameters and code examples

`leboncoin/listing` · data API · Leboncoin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/leboncoin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=leboncoin%2Flisting#inspect)

**Price:** about $0.004 per call · **Modes:** sync

Checking one listing found with search or pasted as a leboncoin.fr/ad/ URL: is it still online, and its price, description, photos and location.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.004)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=leboncoin%2Flisting#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=leboncoin%2Flisting#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "leboncoin/listing", "listing_id": 3334646864}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('leboncoin/listing', {'listing_id': 3334646864})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("leboncoin/listing", {
  "listing_id": 3334646864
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
	result, err := c.Run(ctx, "leboncoin/listing", sandbase.Params{
		"listing_id": 3334646864,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/leboncoin/listing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A listing URL, e.g. https://www.leboncoin.fr/ad/velos/3334646864. Pattern: ^https?://(?:www\.)?leboncoin\.fr/ad/[a-z0-9_]+/[0-9]+.  |
| `listing_id` | number |  | Numeric listing id from search, e.g. 3334646864.  |

## Details

This API retrieves detailed data for a single Leboncoin listing, including its availability status, pricing, photos, description, and location metadata. It accepts either a numeric listing ID or a standard Leboncoin ad URL as an input parameter.

### Use cases

- Verify whether a previously saved listing is still active or has been taken down.
- Extract complete item descriptions and full-resolution photo URLs for a specific ad.
- Monitor price changes and refresh timestamps for high-value items over time.
- Retrieve the seller type, department, and postal code associated with a listing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/leboncoin/listing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 3334646864}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `listing_id` | number | No | Numeric listing id from search, e.g. 3334646864. |
| `url` | string | No | A listing URL, e.g. https://www.leboncoin.fr/ad/velos/3334646864. Pattern: ^https?://(?:www\.)?leboncoin\.fr/ad/[a-z0-9_]+/[0-9]+. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "availability": "unavailable",
  "currency": "EUR",
  "listing": null,
  "listing_id": 3334646864,
  "observed_at_ms": 1798333089028,
  "source_status": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `availability` | Current status of the listing, such as 'unavailable' or active. |
| `currency` | Three-letter currency code for the listing's price, typically 'EUR'. |
| `listing` | Object containing the full ad attributes like title, price, photos, and location, or null if the item is unavailable. |
| `listing_id` | Unique numeric identifier of the requested listing. |
| `observed_at_ms` | Unix timestamp in milliseconds when the listing status was recorded. |
| `source_status` | Raw status code or message returned by the source platform, if applicable. |

### Notes

- You can supply either 'listing_id' or 'url', where URLs must match the pattern '^https?://(?:www\.)?leboncoin\.fr/ad/[a-z0-9_]+/[0-9]+'.
- If an ad is removed or expired, 'availability' returns 'unavailable' and the 'listing' object is null.
- Real estate listings in category 9 (homes for sale) cannot be retrieved with this endpoint; track them using [leboncoin/search](/apis/leboncoin/search) instead.
- Private seller names, phone numbers, and email addresses are automatically omitted or masked from the output.
- Data comes from Leboncoin and is returned as the source publishes it.

### Pricing

$0.004 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/leboncoin/listing.json`](../../../catalog/models/leboncoin/listing.json) · Store page: https://www.sandbase.ai/model/leboncoin/listing
