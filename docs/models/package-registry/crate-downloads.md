# Package Registry Rust Crate Daily Downloads API: pricing, parameters and code examples

`package-registry/crate-downloads` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-downloads#inspect)

**Price:** $0.001667 per run in this example (actual price may vary) · **Modes:** sync

Retrieve daily download counts for a specified Rust crate over the past 90 days across all versions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001667 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001667)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-downloads#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-downloads#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/crate-downloads", "name": "serde"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/crate-downloads', {'name': 'serde'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/crate-downloads", {
  "name": "serde"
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
	result, err := c.Run(ctx, "package-registry/crate-downloads", sandbase.Params{
		"name": "serde",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/crate-downloads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Crate name such as serde or tokio, or a crates.io link. A crate that does not exist returns an empty result.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This API returns day-by-day download metrics for an individual Rust crate aggregated across all its versions for the last 90 days. Users supply a crate name or a crates.io URL to retrieve chronological historical data. Results are ordered starting from the oldest recorded date.

### Use cases

- Track adoption velocity and usage patterns for a given Rust dependency.
- Compare day-to-day download shifts across the ecosystem to identify trending packages.
- Analyze seasonal or weekday variations in software download activity.
- Display download charts within developer tools and open-source project dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/crate-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "serde"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Crate name such as serde or tokio, or a crates.io link. A crate that does not exist returns an empty result. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "crate_downloads",
  "count": 90,
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Rust crate metadata from crates.io API (https://crates.io/api/v1/), accessed within official <=1 req/s crawler policy with persistent local caching.",
      "collected_at": "2026-12-27T14:54:20+00:00",
      "date": "2026-09-29",
      "downloads_count": 5312721,
      "license": "Public-Registry-Metadata",
      "name": "serde",
      "platform": "package_registry",
      "rank": 1,
      "source": "crates"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of daily download records returned in the response. |
| `results[].name` | Name of the requested Rust crate. |
| `results[].date` | Date for which the download total was measured. |
| `results[].downloads_count` | Total downloads recorded for all versions of the crate on this date. |
| `results[].rank` | Sequence position of the day within the chronological result set. |
| `results[].collected_at` | Timestamp indicating when the metric was logged. |
| `results[].source` | Identifier of the upstream repository source. |

### Notes

- Accepts either a plain crate name or a direct crates.io link.
- Providing a non-existent crate name yields an empty results array.
- The limit parameter restricts the maximum number of daily entries returned.

### Pricing

$0.001667 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/crate-downloads.json`](../../../catalog/models/package-registry/crate-downloads.json) · Store page: https://www.sandbase.ai/model/package-registry/crate-downloads
