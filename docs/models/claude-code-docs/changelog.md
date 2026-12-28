# Claude Code Docs Changelog API: pricing, parameters and code examples

`claude-code-docs/changelog` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/claude-code-docs.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Fchangelog#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To check when a Claude Code feature, flag or fix shipped, or what changed since a given version.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=claude-code-docs%2Fchangelog#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=claude-code-docs%2Fchangelog#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/changelog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/changelog', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("claude-code-docs/changelog", {});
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
	result, err := c.Run(ctx, "claude-code-docs/changelog", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/claude-code-docs/changelog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Keep only items containing this text (case-insensitive) and the releases that have one.  |
| `limit` | number |  | Releases per page. Defaults to 10.  |
| `offset` | number |  | Defaults to 0.  |
| `version` | string |  | Exact version, e.g. `2.1.300`. Pattern: ^v?[0-9]+(\.[0-9]+)*$.  |
| `since_version` | string |  | Only releases newer than this version. Pattern: ^v?[0-9]+(\.[0-9]+)*$.  |

## Details

This API retrieves release notes for Claude Code, returning release versions, publication dates, and categorized change items sorted newest first. It accepts optional filters for exact version, releases strictly newer than a specified version, text search across changes, and pagination parameters.

### Use cases

- Check which Claude Code version introduced a specific command, setting, or CLI flag.
- Retrieve all release notes and bug fixes published since your currently installed version.
- Track updates matching a keyword such as sandbox, OpenTelemetry, or plugins.
- Fetch detailed release notes and itemized changes for a specific version number.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/changelog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Releases per page. Defaults to 10. |
| `offset` | number | No | Defaults to 0. |
| `q` | string | No | Keep only items containing this text (case-insensitive) and the releases that have one. |
| `since_version` | string | No | Only releases newer than this version. Pattern: ^v?[0-9]+(\.[0-9]+)*$. |
| `version` | string | No | Exact version, e.g. `2.1.300`. Pattern: ^v?[0-9]+(\.[0-9]+)*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "entries": [
    {
      "date": "2026-12-11",
      "date_text": "December 11, 2026",
      "item_count": 83,
      "items": [
        {
          "category": "Added",
          "text": "Added `sandbox.allowNewRepositories` for macOS: with it on, sandboxed commands can clone or create git repositories inside your project"
        }
      ],
      "url": "https://code.claude.com/docs/en/changelog#2-1-346",
      "version": "2.1.346"
    }
  ],
  "latest_version": "2.1.346",
  "next_offset": 10,
  "observed_at_ms": 1797167772717,
  "query": {
    "limit": 10,
    "offset": 0,
    "q": null,
    "since_version": null,
    "version": null
  },
  "source_url": "https://code.claude.com/docs/en/changelog.md",
  "total_count": 458
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of release entries returned in the current page. |
| `total_count` | The total number of release entries matching the query criteria. |
| `latest_version` | The most recent Claude Code release version available. |
| `next_offset` | The offset value to pass in the next request to fetch the subsequent page of results. |
| `entries[].version` | The version identifier for the release entry, such as 2.1.346. |
| `entries[].date` | The publication date of the release formatted as YYYY-MM-DD. |
| `entries[].item_count` | The total count of individual changelog items associated with the release. |
| `entries[].items[].category` | The classification category for the change item, such as Added. |
| `entries[].items[].text` | The text description detailing the feature, fix, or update in the release. |
| `entries[].url` | The direct web URL linking to the release entry in the official documentation. |

### Notes

- Pagination uses `limit` (defaults to 10) and `offset` (defaults to 0), with `next_offset` indicating the subsequent page.
- Version parameters `version` and `since_version` accept version strings formatted like `2.1.300` or prefixed with `v`.
- Querying an unknown `version` returns a `not_found` error response.
- To search across standard documentation rather than release notes, use [claude-code-docs/search-docs](/apis/claude-code-docs/search-docs).
- Data comes from Claude Code Docs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/changelog.json`](../../../catalog/models/claude-code-docs/changelog.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/changelog
