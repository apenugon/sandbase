# Etimad Tenders List Lookups API: pricing, parameters and code examples

`etimad/list-lookups` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etimad.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etimad%2Flist-lookups#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects filters, or to map an id back to its label.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etimad%2Flist-lookups#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etimad%2Flist-lookups#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/list-lookups", "kind": "regions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/list-lookups', {'kind': 'regions'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etimad/list-lookups", {
  "kind": "regions"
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
	result, err := c.Run(ctx, "etimad/list-lookups", sandbase.Params{
		"kind": "regions",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etimad/list-lookups` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string | yes | Kind.  |
| `limit` | number |  | Maximum items to return (default: all; agencies default 200).  |
| `query` | string |  | Case-insensitive substring filter on the label (applied locally).  |
| `activity_id` | number |  | Required for kind=sub_activities: the main activity id.  |

## Details

This API returns reference vocabularies used across Etimad search portals, including Saudi regions, government agencies, tender types, and activity classifications. Requests require the `kind` parameter to select the vocabulary category, and can optionally include `activity_id`, `query`, or `limit` to filter results.

### Use cases

- Retrieve valid agency and region IDs to construct query filters for search endpoints.
- Map raw ID strings from tender records back to their official Arabic names for display.
- Search for 12-digit Saudi government agency codes using partial entity names.
- Populate dropdown menus in procurement interfaces with official tender and announcement categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/list-lookups" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "regions"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_id` | number | No | Required for kind=sub_activities: the main activity id. |
| `kind` | string | Yes | Kind. |
| `limit` | number | No | Maximum items to return (default: all; agencies default 200). |
| `query` | string | No | Case-insensitive substring filter on the label (applied locally). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 13,
  "items": [
    {
      "group": null,
      "id": "1",
      "name": "منطقة الرياض"
    }
  ],
  "kind": "regions",
  "observed_at_ms": 1797168222471,
  "source_url": "https://tenders.etimad.sa/Tender/GetAreasAsync",
  "total": 13
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of lookup items returned in the current response. |
| `items[]` | Array of vocabulary entries matching the requested type and filters. |
| `items[].group` | Grouping category for the lookup item, or null if no group is assigned. |
| `items[].id` | Lookup identifier formatted as a string, matching the ID format expected by search filters. |
| `items[].name` | Official Arabic label for the lookup item. |
| `kind` | The vocabulary type returned, such as regions, activities, or agencies. |
| `observed_at_ms` | Unix timestamp in milliseconds when the lookup data was fetched from the source. |
| `source_url` | The Etimad endpoint URL from which this vocabulary set was retrieved. |
| `total` | Total count of records available for the requested vocabulary type. |

### Notes

- When requesting `kind=sub_activities`, providing a valid integer `activity_id` is required.
- All entity and category names are returned exclusively in Arabic, as the upstream portal does not maintain English translations.
- The agencies list defaults to 200 items; use the `query` parameter to perform substring searches across the approximately 1,800 registered government bodies.
- IDs from this API can be passed directly as filter parameters to [etimad/search-tenders](/apis/etimad/search-tenders) and [etimad/search-announcements](/apis/etimad/search-announcements).
- Data comes from Etimad Tenders and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/list-lookups.json`](../../../catalog/models/etimad/list-lookups.json) · Store page: https://www.sandbase.ai/model/etimad/list-lookups
