# iQIYI Video and Album Heat Scores API: pricing, parameters and code examples

`iqiyi/video-heat` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fvideo-heat#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up iQIYI popularity heat scores for specified video and album identifiers.

## Pricing

- Depends on parameters (`params.targets`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.targets ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fvideo-heat#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fvideo-heat#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/video-heat", "targets": ["5585179985456401", "2832146796149801"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/video-heat', {'targets': ['5585179985456401', '2832146796149801']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/video-heat", {
  "targets": [
    "5585179985456401",
    "2832146796149801"
  ]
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
	result, err := c.Run(ctx, "iqiyi/video-heat", sandbase.Params{
		"targets": []any{"5585179985456401", "2832146796149801"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/video-heat` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `targets` | array | yes | An array of 1 to 20 numeric album or video IDs, without repeats: the album_id or id on toplist, hot_lists or library rows.  |

## Details

Retrieve official iQIYI heat index scores for specific video or album IDs. The endpoint accepts an array of unique numeric IDs and returns the corresponding engagement score for each found title. Values represent iQIYI's platform heat metric rather than direct view counts.

### Use cases

- Compare audience engagement metrics across multiple iQIYI drama series.
- Track popularity changes for specific show episodes over time.
- Verify the trending status of newly released streaming titles.
- Populate internal media analytics dashboards with official platform heat indicators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/video-heat" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["5585179985456401", "2832146796149801"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `targets` | array<string> | Yes | An array of 1 to 20 numeric album or video IDs, without repeats: the album_id or id on toplist, hot_lists or library rows. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_heat",
  "count": 2,
  "platform": "iqiyi",
  "results": [
    {
      "heat_count": 7299,
      "id": "5585179985456401",
      "platform": "iqiyi"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of action executed for the query. |
| `count` | The total number of matching items returned in the response. |
| `platform` | The streaming platform name for the overall response. |
| `results` | A list of records containing heat scores for each found ID. |
| `results[].heat_count` | The numeric heat score assigned by iQIYI. |
| `results[].id` | The unique numeric video or album identifier. |
| `results[].platform` | The platform associated with the individual result item. |

### Notes

- The targets array accepts between 1 and 20 unique numeric album or video IDs.
- Identifiers that have no heat score recorded are omitted from the results array.
- The limit parameter restricts the maximum number of rows returned in the response.

### Pricing

$0.001 per item in `targets`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/video-heat.json`](../../../catalog/models/iqiyi/video-heat.json) · Store page: https://www.sandbase.ai/model/iqiyi/video-heat
