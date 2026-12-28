# OpenStreetMap Element History API: pricing, parameters and code examples

`openstreetmap/element-history` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openstreetmap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openstreetmap%2Felement-history#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Audit how an element changed over time, or find who last edited it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openstreetmap%2Felement-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openstreetmap%2Felement-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/element-history", "id": 10, "type": "node"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/element-history', {'id': 10, 'type': 'node'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("openstreetmap/element-history", {
  "id": 10,
  "type": "node"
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
	result, err := c.Run(ctx, "openstreetmap/element-history", sandbase.Params{
		"id": 10,
		"type": "node",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/openstreetmap/element-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | number | yes | Numeric OSM element id.  |
| `type` | string | yes | OSM element type.  |

## Details

This API retrieves the full version history of a single OpenStreetMap element, ordered chronologically from oldest to newest. It requires the numeric element ID and the element type, such as a node, way, or relation. Each record in the history includes associated tags, coordinates, changeset identifiers, editor usernames, and deletion flags.

### Use cases

- Audit geometric and tag modifications made to a specific road, building, or point of interest over time.
- Identify which editor made the most recent change to a disputed map feature.
- Determine the exact timestamp and changeset in which an element was deleted or restored.
- Track changes to coordinate positions across historical revisions of a node.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/element-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": 10, "type": "node"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | number | Yes | Numeric OSM element id. |
| `type` | string | Yes | OSM element type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": 10,
  "observed_at_ms": 1797167851789,
  "source_url": "https://www.openstreetmap.org/api/0.6/node/10/history.json",
  "type": "node",
  "url": "https://www.openstreetmap.org/node/10",
  "version_count": 16,
  "versions": [
    {
      "changeset": 4,
      "id": 10,
      "lat": null,
      "lon": null,
      "members": null,
      "nodes": null,
      "tags": {},
      "timestamp": "2005-04-18T15:12:33Z",
      "type": "node",
      "uid": 143,
      "url": "https://www.openstreetmap.org/node/10",
      "user": "sxpert",
      "version": 1,
      "visible": false
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric identifier of the OpenStreetMap element. |
| `type` | The OpenStreetMap element type (e.g., node, way, or relation). |
| `version_count` | The total number of historical revisions recorded for the element. |
| `versions[].version` | The sequential revision number for this specific state of the element. |
| `versions[].visible` | Indicates whether the element existed at this version; set to false if the version represents a deletion. |
| `versions[].timestamp` | The date and time this version was saved, formatted as an ISO 8601 UTC timestamp. |
| `versions[].changeset` | The numeric identifier of the changeset in which this edit was committed. |
| `versions[].user` | The display username of the OpenStreetMap user who submitted the edit. |
| `versions[].lat` | The latitude coordinate in decimal degrees for a node, or null if deleted or not applicable. |
| `versions[].tags` | A key-value map containing the OpenStreetMap tag metadata attached to the element during this version. |

### Notes

- Deleted versions return visible: false and typically have null values for coordinates (lat, lon) and geometry arrays.
- To inspect only the current state of a feature instead of its entire history, use [openstreetmap/get-element](/apis/openstreetmap/get-element).
- To inspect the metadata and discussions related to a specific edit batch, query the changeset ID using [openstreetmap/changesets](/apis/openstreetmap/changesets).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/element-history.json`](../../../catalog/models/openstreetmap/element-history.json) · Store page: https://www.sandbase.ai/model/openstreetmap/element-history
