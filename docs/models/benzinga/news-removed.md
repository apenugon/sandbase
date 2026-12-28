# Benzinga News Removed API: pricing, parameters and code examples

`benzinga/news-removed` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/benzinga.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=benzinga%2Fnews-removed#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Use this when you keep a copy of Benzinga news and need to know which stories have been withdrawn so you can drop them, which Schedule C.10 requires.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=benzinga%2Fnews-removed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=benzinga%2Fnews-removed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/news-removed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/news-removed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("benzinga/news-removed", {});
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
	result, err := c.Run(ctx, "benzinga/news-removed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/benzinga/news-removed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page offset. Upstream caps pageSize multiplied by page at 10000, so narrow with updatedSince rather than paging deep.  |
| `pageSize` | number |  | Number of removal records returned, maximum 1000. Raise it when reconciling a backlog in one call.  |
| `updatedSince` | number |  | Unix timestamp in UTC; set it to the time of your last sync so you only receive removals recorded since then.  |

## Details

This API returns a list of identifiers for Benzinga news stories that have been withdrawn or retracted. It accepts optional pagination parameters (`page`, `pageSize`) and an `updatedSince` timestamp to filter for removals logged after a specific time. Each returned record contains only the story ID and the removal timestamp, without article body or headline content.

### Use cases

- Purge retracted articles from local storage to remain compliant with content licensing agreements.
- Delete withdrawn stories from customer-facing search indexes and news feeds.
- Filter out retracted articles when training quantitative models or calculating historical news sentiment.
- Reconcile a local news database after downtime by querying removals that occurred since the last sync timestamp.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/news-removed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset. Upstream caps pageSize multiplied by page at 10000, so narrow with updatedSince rather than paging deep. |
| `pageSize` | number | No | Number of removal records returned, maximum 1000. Raise it when reconciling a backlog in one call. |
| `updatedSince` | number | No | Unix timestamp in UTC; set it to the time of your last sync so you only receive removals recorded since then. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "id": 40844452,
    "updated": "Sun, 13 Dec 2026 16:47:42 -0400"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].id` | Unique integer identifier of the retracted story that must be dropped from local copies. |
| `[].updated` | Timestamp indicating when the retraction was recorded, formatted as an RFC 2822 date string with timezone offset. |

### Notes

- The `updatedSince` parameter expects a UTC Unix timestamp in seconds to return only removals recorded since that time.
- Pagination is offset-based via `page` and `pageSize` (maximum 1,000), with the total offset (`page` multiplied by `pageSize`) capped at 10,000.
- The endpoint returns an empty array when no stories have been withdrawn within the requested timeframe.
- This feed only lists withdrawals and contains no article text; use [benzinga/news-search](/apis/benzinga/news-search) to retrieve story content.
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-removed.json`](../../../catalog/models/benzinga/news-removed.json) · Store page: https://www.sandbase.ai/model/benzinga/news-removed
