# Package Registry Rust Crate Rankings API: pricing, parameters and code examples

`package-registry/crate-rankings` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-rankings#inspect)

**Price:** $0.007188 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked Rust crates from crates.io by all-time downloads, recent downloads, newest releases, or recent modifications.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-rankings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-rankings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/crate-rankings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/crate-rankings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/crate-rankings", {});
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
	result, err := c.Run(ctx, "package-registry/crate-rankings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/crate-rankings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `ranking` | string |  | Which list: most_downloaded of all time (default), trending for most downloaded recently, newest or changed.  |

## Details

This endpoint returns ranking leaderboards for Rust crates from crates.io. Callers can select rankings by all-time downloads, trending velocity, newest additions, or recently changed packages. Each entry contains crate metadata, download counts, version details, and repository links.

### Use cases

- Track the most widely used dependencies across the Rust software ecosystem.
- Discover newly registered crates gaining early traction.
- Monitor active crates that recently released revisions.
- Audit dependency popularity by comparing 90-day and all-time download counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/crate-rankings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ranking` | string | No | Which list: most_downloaded of all time (default), trending for most downloaded recently, newest or changed. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "crate_rankings",
  "count": 10,
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Rust crate metadata from crates.io API (https://crates.io/api/v1/), accessed within official <=1 req/s crawler policy with persistent local caching.",
      "collected_at": "2026-12-27T14:54:28+00:00",
      "created_at": "2018-10-29T14:28:15+00:00",
      "description": "A Rust port of Google's SwissTable hash map",
      "downloads_90d_count": 1195580983,
      "downloads_count": 3746530525,
      "license": "Public-Registry-Metadata",
      "name": "hashbrown",
      "newest_version": "0.17.2",
      "platform": "package_registry",
      "rank": 1,
      "repository_url": "https://github.com/rust-lang/hashbrown",
      "source": "crates",
      "stable_version": "0.17.2",
      "updated_at": "2026-11-22T01:08:02+00:00",
      "url": "https://crates.io/crates/hashbrown",
      "version": "0.17.2",
      "version_count": 57
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | The position of the crate within the selected ranking list. |
| `results[].name` | The registered crate name on crates.io. |
| `results[].description` | A brief summary of what the crate does. |
| `results[].version` | The current version string for the crate. |
| `results[].downloads_count` | The total lifetime download count for the crate. |
| `results[].downloads_90d_count` | The download count recorded over the past 90 days. |
| `results[].repository_url` | The web address of the source code repository. |
| `results[].updated_at` | The ISO 8601 timestamp when the crate was last modified. |

### Notes

- Supported values for the `ranking` parameter are `most_downloaded`, `trending`, `newest`, and `changed`.
- The default ranking list is `most_downloaded` if the parameter is omitted.
- The `limit` parameter accepts an integer of 1 or greater to restrict how many results return from the standard top 10 list.

### Pricing

$0.007188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/crate-rankings.json`](../../../catalog/models/package-registry/crate-rankings.json) · Store page: https://www.sandbase.ai/model/package-registry/crate-rankings
