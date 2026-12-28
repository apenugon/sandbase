# Hongguo Short Drama Series Index API: pricing, parameters and code examples

`hongguo/series-index` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fseries-index#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List all series on Hongguo with their identifiers, web links, and platform modification timestamps using cursor pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-index#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-index#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/series-index"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/series-index', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/series-index", {});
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
	result, err := c.Run(ctx, "hongguo/series-index", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/series-index` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

This API returns the complete catalog of short drama series on Hongguo at 500 records per page. Requests require no parameters for the initial call and accept a page token to retrieve subsequent segments. Output rows provide series IDs, destination URLs, partition positions, and timestamp metadata.

### Use cases

- Build a local catalog database of every short drama listed on Hongguo.
- Detect newly modified series by monitoring platform timestamp values.
- Harvest direct detail page links to feed downstream metadata scrapers.
- Measure the total size and partition structure of Hongguo drama inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/series-index" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_index",
  "count": 500,
  "next_page_token": "pt1.uPe9Mwvlulk0xJiSCM6v4bhBjhXdRmF3dZ3ek_uw6jgOIMUv1HV7p4yI4_5EJk9I4YoyVuk1_FKHqDBNk2-V2ck6ja5c1vBMiAt-s_K6bUv-UjMcP3XYlm6rRpfoyZrgxigj4QL15PGM7uMMWvaM3OKaa...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "collected_at": "2026-12-27T08:40:21+00:00",
      "id": "7619636995282701336",
      "index_part": 1,
      "index_part_count": 32,
      "index_snapshot_at": "2026-12-24T13:23:28+00:00",
      "platform": "hongguo",
      "rank": 1,
      "updated_at": "2026-12-23T02:18:56+00:00",
      "url": "https://hongguoduanju.com/detail?series_id=7619636995282701336"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of series entries returned in the current response page. |
| `next_page_token` | The pagination token required to retrieve the next page of catalog entries. |
| `pagination.has_more` | Indicates whether additional pages remain in the catalog. |
| `results[].id` | The unique identifier of the short drama series. |
| `results[].url` | The direct web address for the series detail page on Hongguo. |
| `results[].updated_at` | The timestamp indicating when the platform last modified the series. |
| `results[].index_part` | The partition index number containing the series record. |
| `results[].index_part_count` | The total count of partitions that form the complete catalog snapshot. |
| `results[].index_snapshot_at` | The timestamp when the current partition snapshot was taken. |

### Notes

- Omit page_token for the initial query, then supply the exact next_page_token value from the response to fetch subsequent pages.
- Each call returns up to 500 series records.
- Deduplicate records by series id, as records may repeat across daily snapshot transitions.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/series-index.json`](../../../catalog/models/hongguo/series-index.json) · Store page: https://www.sandbase.ai/model/hongguo/series-index
