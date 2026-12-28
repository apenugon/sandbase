# Package Registry Ruby Gem Version History API: pricing, parameters and code examples

`package-registry/gem-versions` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fgem-versions#inspect)

**Price:** $0.09 per run in this example (actual price may vary) · **Modes:** sync

List release history, download counts, SHA-256 hashes, and license metadata for a specific Ruby gem by name.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.09 |
| limit=100 | 0.09 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.09 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fgem-versions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fgem-versions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/gem-versions", "name": "rails"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/gem-versions', {'name': 'rails'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/gem-versions", {
  "name": "rails"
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
	result, err := c.Run(ctx, "package-registry/gem-versions", sandbase.Params{
		"name": "rails",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/gem-versions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Gem name such as rails or rack, or a rubygems.org link. A gem that does not exist returns an empty result.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |

## Details

This endpoint returns version records for a designated Ruby gem in reverse chronological order. Each entry includes download statistics, Ruby runtime requirements, checksums, and license information. Users query by gem name or a rubygems.org URL and can control the number of returned rows.

### Use cases

- Verify package integrity during dependency installation by comparing SHA-256 checksums.
- Track download counts across releases to evaluate historical adoption trends for specific gems.
- Check required Ruby runtime versions before upgrading project environments.
- Audit license changes across consecutive gem releases for compliance checks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/gem-versions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "rails"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Gem name such as rails or rack, or a rubygems.org link. A gem that does not exist returns an empty result. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "gem_versions",
  "count": 100,
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Ruby gem metadata from RubyGems.org v1 API (https://rubygems.org/api/v1/).",
      "collected_at": "2026-12-27T14:54:27+00:00",
      "downloads_count": 12153029,
      "gem_platform": "ruby",
      "is_prerelease": false,
      "license": "Public-Registry-Metadata",
      "name": "rails",
      "package_licenses": [
        "MIT"
      ],
      "platform": "package_registry",
      "published_at": "2026-11-04T02:47:52+00:00",
      "rank": 1,
      "ruby_version": ">= 3.2.0",
      "sha256": "365c3a0ad2713bd6e60628e5e826622d4ca8dee60b5a7e560e9b20844e9650bc",
      "source": "rubygems",
      "total_count": 523,
      "version": "8.1.4.1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].version` | Version number string for the release. |
| `results[].downloads_count` | Total number of times this specific version was downloaded. |
| `results[].ruby_version` | Required Ruby environment version constraint for the release. |
| `results[].sha256` | SHA-256 cryptographic checksum of the release file. |
| `results[].package_licenses[]` | Software license identifier declared for the gem. |
| `results[].published_at` | Timestamp indicating when the version was officially released. |
| `results[].total_count` | Total number of existing versions recorded for the requested gem. |
| `results[].is_prerelease` | Boolean flag indicating whether the release is marked as a prerelease. |

### Notes

- Provide a gem name such as rails or a full rubygems.org link in the name field.
- Querying a gem that does not exist returns an empty results list.
- The limit parameter accepts values from 1 to 100, defaulting to 100 records.
- Results are ordered newest first.

### Pricing

$0.09 per block of 100 rows: the default 100 rows cost $0.09, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/gem-versions.json`](../../../catalog/models/package-registry/gem-versions.json) · Store page: https://www.sandbase.ai/model/package-registry/gem-versions
