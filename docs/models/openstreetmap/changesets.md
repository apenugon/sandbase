# OpenStreetMap Changesets API: pricing, parameters and code examples

`openstreetmap/changesets` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openstreetmap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fchangesets#inspect)

**Price:** about $0.01 per call · **Modes:** sync

See who edited an area recently and with which tools; auditing a local copy.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openstreetmap%2Fchangesets#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openstreetmap%2Fchangesets#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/changesets", "bbox": "-51.232,-30.034,-51.229,-30.0315"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/changesets', {'bbox': '-51.232,-30.034,-51.229,-30.0315'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("openstreetmap/changesets", {
  "bbox": "-51.232,-30.034,-51.229,-30.0315"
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
	result, err := c.Run(ctx, "openstreetmap/changesets", sandbase.Params{
		"bbox": "-51.232,-30.034,-51.229,-30.0315",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/openstreetmap/changesets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bbox` | string |  | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$.  |
| `limit` | number |  | Limit.  |
| `closed_only` | boolean |  | Closed only.  |
| `display_name` | string |  | Only changesets by this OSM user.  |

## Details

This API retrieves recent OpenStreetMap changesets in reverse chronological order based on geographic boundaries or user accounts. Queries can be filtered by a bounding box, OSM editor display name, open or closed status, and a result limit. Each returned changeset includes total edit counts, bounding coordinates, editor metadata, and submission tags.

### Use cases

- Monitor recent map edits and deletions within a specific geographic bounding box.
- Audit the editing activity, tool usage, and changeset comments of a specific OpenStreetMap contributor.
- Track automated bot edits or large-scale reverts affecting regional map features.
- Verify recent map changes prior to updating a local OpenStreetMap database extract.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/changesets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbox": "-51.232,-30.034,-51.229,-30.0315"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | No | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$. |
| `closed_only` | boolean | No | Closed only. |
| `display_name` | string | No | Only changesets by this OSM user. |
| `limit` | number | No | Limit. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "changesets": [
    {
      "bounds": {
        "max_lat": 63.7621317,
        "max_lon": 174.8437384,
        "min_lat": -37.8192121,
        "min_lon": -123.2564483
      },
      "changes_count": 102,
      "closed_at": "2026-12-11T09:08:28Z",
      "comments_count": 2,
      "created_at": "2026-12-11T09:08:28Z",
      "created_count": 0,
      "deleted_count": 102,
      "id": 193141482,
      "modified_count": 0,
      "open": false,
      "tags": {
        "bot": "yes",
        "comment": "revert undiscussed import",
        "created_by": "osmtools/30252 (linux)"
      },
      "uid": 5164,
      "url": "https://www.openstreetmap.org/changeset/193141482",
      "user": "woodpeck"
    }
  ],
  "count": 20,
  "observed_at_ms": 1797262628959,
  "source_url": "https://www.openstreetmap.org/api/0.6/changesets.json?bbox=-51.232%2C-30.034%2C-51.229%2C-30.0315&limit=20"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `changesets[].id` | Unique integer identifier for the OpenStreetMap changeset. |
| `changesets[].user` | Display name of the OpenStreetMap user who created the changeset. |
| `changesets[].uid` | Numeric user ID of the changeset author. |
| `changesets[].created_at` | ISO 8601 UTC timestamp indicating when the changeset was opened. |
| `changesets[].closed_at` | ISO 8601 UTC timestamp indicating when the changeset was closed. |
| `changesets[].open` | Boolean flag indicating whether the changeset is still accepting edits. |
| `changesets[].changes_count` | Total count of map element creations, modifications, and deletions in the changeset. |
| `changesets[].bounds` | Object containing the min_lat, max_lat, min_lon, and max_lon decimal degree boundaries for all edits in the changeset. |
| `changesets[].tags` | Key-value metadata dictionary containing properties such as editor comment, created_by software, and bot flags. |
| `count` | Total number of changeset records returned in the response array. |

### Notes

- The `bbox` parameter must be formatted as comma-separated WGS84 coordinates in `min_lon,min_lat,max_lon,max_lat` order.
- Results default to newest first, with output restricted to the value specified in the `limit` parameter.
- To inspect specific geometry or data edited within these changesets, use [openstreetmap/map-bbox](/apis/openstreetmap/map-bbox) or query individual element versions with [openstreetmap/element-history](/apis/openstreetmap/element-history).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/changesets.json`](../../../catalog/models/openstreetmap/changesets.json) · Store page: https://www.sandbase.ai/model/openstreetmap/changesets
