# Package Registry Rust Crate Dependents API: pricing, parameters and code examples

`package-registry/crate-dependents` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fcrate-dependents#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List crates that depend on a specified Rust crate, sorted from most to least downloaded. Provide a crate name or crates.io URL to inspect downstream dependency types and version requirements.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-dependents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fcrate-dependents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/crate-dependents", "name": "serde"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/crate-dependents', {'name': 'serde'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/crate-dependents", {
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
	result, err := c.Run(ctx, "package-registry/crate-dependents", sandbase.Params{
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

Same call via the path form: `POST /v1/api/package-registry/crate-dependents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Crate name such as serde or tokio, or a crates.io link. A crate that does not exist returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves packages that list a target Rust crate as a dependency, ordered by total download count. Responses provide version requirements, feature settings, and dependency classifications such as normal or dev. Supply a crate name or link to inspect downstream usage across the ecosystem.

### Use cases

- Assess the downstream ecosystem footprint of a Rust library before introducing breaking changes.
- Identify top community crates that rely on a specific dependency.
- Audit whether consumers enable default features or configure the crate as optional.
- Track which version ranges downstream maintainers specify for your package.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/crate-dependents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "serde"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Crate name such as serde or tokio, or a crates.io link. A crate that does not exist returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "crate_dependents",
  "count": 20,
  "next_page_token": "pt1.TPJL4txufdQdWVOoM53cJWTFI27oXl98ClkH7zh0SlrKrWshxpqwZEfvll2gxQn4tzaGgGQ7Cnjly_x6AVNaY0-HEbnlAbsf5GH0inClEcVkeRQyrY0J2hUsDACd1qeVsrtUixAwxWgqh2Dyk5WtaXEc0...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Rust crate metadata from crates.io API (https://crates.io/api/v1/), accessed within official <=1 req/s crawler policy with persistent local caching.",
      "collected_at": "2026-12-27T14:54:23+00:00",
      "default_features": false,
      "dependency_kind": "normal",
      "downloads_count": 3746530525,
      "is_optional": true,
      "license": "Public-Registry-Metadata",
      "name": "hashbrown",
      "platform": "package_registry",
      "rank": 1,
      "requirement": "^1.0.220",
      "source": "crates",
      "total_count": 159358,
      "url": "https://crates.io/crates/hashbrown",
      "version": "0.17.2"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of dependent crates returned in the current response page. |
| `next_page_token` | The pagination token used to access the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of dependent crates are available. |
| `results[].name` | The name of the dependent crate. |
| `results[].downloads_count` | The total lifetime download count recorded for the dependent crate. |
| `results[].dependency_kind` | The category of dependency, such as normal, dev, or build. |
| `results[].requirement` | The semver version requirement string defined for the target crate. |
| `results[].is_optional` | Indicates whether the dependent crate treats the target crate as an optional dependency. |
| `results[].default_features` | Indicates whether the dependent crate enables default features on the target crate. |
| `results[].version` | The latest indexed version of the dependent crate. |

### Notes

- Accepts either a plain crate name or a full crates.io URL as the name parameter.
- Results return up to 20 items per call; pass next_page_token as page_token to fetch subsequent records.
- Querying a crate name that does not exist returns an empty results list.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/crate-dependents.json`](../../../catalog/models/package-registry/crate-dependents.json) · Store page: https://www.sandbase.ai/model/package-registry/crate-dependents
