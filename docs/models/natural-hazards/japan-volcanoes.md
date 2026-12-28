# Natural Hazards Japan Volcano Warnings API: pricing, parameters and code examples

`natural-hazards/japan-volcanoes` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-volcanoes#inspect)

**Price:** $0.018479 per run in this example (actual price may vary) · **Modes:** sync

List active volcanic eruption warnings across Japan with alert levels and affected municipalities using optional Japanese keywords and result limits.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018479 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018479)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-volcanoes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-volcanoes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-volcanoes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-volcanoes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-volcanoes", {});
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
	result, err := c.Run(ctx, "natural-hazards/japan-volcanoes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/japan-volcanoes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Volcano name, warning level or words from the summary, in Japanese; every volcano with a warning when left out.  |

## Details

This endpoint returns current volcanic eruption warnings in Japan in Japanese. Users can query by keyword such as a volcano name or alert category, or retrieve all active warnings at once. An optional limit parameter controls the maximum count of returned entries.

### Use cases

- Display current Japanese volcanic alert statuses on regional risk dashboards.
- Filter for specific volcanoes to identify local municipal warnings.
- Track alert classifications across Japanese volcanic regions for geological research.
- Integrate volcanic hazard data into regional public awareness applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-volcanoes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Volcano name, warning level or words from the summary, in Japanese; every volcano with a warning when left out. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "japan_volcanoes",
  "count": 11,
  "platform": "natural_hazards",
  "results": [
    {
      "affected_municipalities": [
        "東京都小笠原村"
      ],
      "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
      "collected_at": "2026-12-27T14:53:59+00:00",
      "headline": "硫黄島：火口周辺危険（継続）",
      "license": "CC-BY-4.0-compatible",
      "name": "硫黄島",
      "platform": "natural_hazards",
      "publishing_office": "気象庁",
      "rank": 1,
      "report_at": "2007-12-01T01:01:00+00:00",
      "source": "jma",
      "total_count": 11,
      "volcano_code": "329",
      "warning_level": "火口周辺危険"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of volcano warning entries returned in the current response. |
| `results[].name` | Name of the volcano in Japanese. |
| `results[].volcano_code` | Official numerical identification code assigned to the volcano. |
| `results[].warning_level` | Active alert category or warning level description in Japanese. |
| `results[].headline` | Summary headline detailing the volcano name and current warning status. |
| `results[].affected_municipalities[]` | Local government municipality subject to the volcanic warning. |
| `results[].report_at` | Timestamp indicating when the warning was officially issued. |

### Notes

- Search keywords must be provided in Japanese to match volcano names, alert levels, or summary texts.
- Omitting the keyword parameter returns every Japanese volcano currently holding an elevated warning.
- Results do not use pagination; setting the limit parameter only caps the maximum number of items returned in the single call.
- Volcanoes not returned in the list currently have normal activity with no active warning.

### Pricing

$0.018479 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-volcanoes.json`](../../../catalog/models/natural-hazards/japan-volcanoes.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-volcanoes
