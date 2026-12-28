# Forex Factory Event Graph API: pricing, parameters and code examples

`forexfactory/event-graph` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/forex-factory.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=forexfactory%2Fevent-graph#inspect)

**Price:** about $0.01 per call · **Modes:** sync

For charting or computing over an indicator's history; event_history gives the same releases as paged strings with links.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=forexfactory%2Fevent-graph#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=forexfactory%2Fevent-graph#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-graph", "event_id": 148235}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-graph', {'event_id': 148235})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("forexfactory/event-graph", {
  "event_id": 148235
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
	result, err := c.Run(ctx, "forexfactory/event-graph", sandbase.Params{
		"event_id": 148235,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/forexfactory/event-graph` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Most recent points to return (the site's chart asks for 100).  |
| `event_id` | number | yes | Any release event id of the indicator (from list_events).  |

## Details

This API returns the chronological time series of an economic indicator, providing numeric and formatted values for actuals, forecasts, and revisions across releases. It requires an indicator's `event_id` and accepts an optional `limit` parameter to set the number of recent historical data points to return.

### Use cases

- Rendering historical charts comparing actual indicator outcomes against consensus forecasts.
- Computing macroeconomic surprise metrics and variance distributions over past releases.
- Backtesting trading models against numerical historical economic data points.
- Tracking historical revisions to preliminary economic reports over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-graph" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 148235}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | number | Yes | Any release event id of the indicator (from list_events). |
| `limit` | number | No | Most recent points to return (the site's chart asks for 100). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "decimals": 1,
  "ebase_id": 85,
  "event_id": 148235,
  "interval": "MN1",
  "is_more": true,
  "observed_at_ms": 1797262552231,
  "point_count": 100,
  "points": [
    {
      "actual": 0.2,
      "actual_formatted": "0.2%",
      "dateline": 1535632200,
      "datetime_utc": "2018-08-30T12:30:00Z",
      "event_id": 89388,
      "forecast": 0.2,
      "forecast_formatted": "0.2%",
      "is_most_recent": false,
      "period": "Aug 2018",
      "revision": null,
      "revision_formatted": null
    }
  ],
  "source_url": "https://www.forexfactory.com/calendar/graph/148235?limit=100&site_id=1"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `point_count` | The total number of historical data points returned in the points array. |
| `is_more` | A boolean indicating whether additional historical data points exist prior to the returned set. |
| `points[].datetime_utc` | The release date and time represented as an ISO 8601 UTC timestamp. |
| `points[].dateline` | The release date and time represented as a Unix epoch timestamp in seconds. |
| `points[].period` | The reference reporting period for the release, such as the month and year. |
| `points[].actual` | The numeric released value, or null if not yet reported. |
| `points[].actual_formatted` | The actual value formatted as a string with display units, such as percentages. |
| `points[].forecast` | The numeric consensus forecast value prior to the release. |
| `points[].revision` | The revised numeric value if the release was updated after publication, otherwise null. |

### Notes

- Event IDs can be retrieved by querying [forexfactory/list-events](/apis/forexfactory/list-events).
- Results in `points` are ordered chronologically from oldest to newest up to the specified `limit`.
- When `is_more` is true, older historical releases exist beyond the retrieved limit.
- To retrieve historical releases formatted as paginated table rows with links rather than chart series points, use [forexfactory/event-history](/apis/forexfactory/event-history).
- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-graph.json`](../../../catalog/models/forexfactory/event-graph.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-graph
