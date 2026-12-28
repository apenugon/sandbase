# DataForSEO Keyword Trend by Region API: pricing, parameters and code examples

`dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fkeywords_data%2Fdataforseo_trends%2Fsubregion_interests%2Flive#inspect)

**Price:** $0.0024 per call · **Modes:** sync

Get keyword interest split by subregion from an independent trends dataset. DataForSEO Trends subregion interest for up to 5 keywords.

## Pricing

- **$0.0024 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fkeywords_data%2Fdataforseo_trends%2Fsubregion_interests%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fkeywords_data%2Fdataforseo_trends%2Fsubregion_interests%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live", "keywords": ["running shoes"], "location_code": 2840}'
```

**Python** ([sdk/python](../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live', {'keywords': ['running shoes'], 'location_code': 2840})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live", {
  "keywords": [
    "running shoes"
  ],
  "location_code": 2840
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live", sandbase.Params{
		"keywords": []any{"running shoes"},
		"location_code": 2840,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keywords` | array |  | List of keywords (up to 100 per call).  |
| `location_code` | integer |  | Location code, e.g. 2840 for the United States.  |

## Details

Returns relative search interest for each keyword, split by subregion (for example, US states) within one location. Send a `keywords` list and a `location_code`.

### Use cases

- Compare demand for `running shoes` across US states to pick regions for a local ad campaign.
- Find the subregions with the lowest interest to spot markets where a product is underserved.
- Build a regional heat map of keyword interest for a market research report.
- Check whether interest in a product term is concentrated in a few subregions or spread evenly.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["running shoes"], "location_code": 2840}'
```

The result is returned in `outputs[0]`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keywords` | array | No | List of keywords (up to 100 per call). |
| `location_code` | integer | No | Location code, e.g. 2840 for the United States. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "status_code": 20000,
  "status_message": "Ok.",
  "tasks": [
    {
      "data": {
        "api": "keywords_data",
        "function": "subregion_interests",
        "keywords": [
          "running shoes"
        ],
        "location_code": 2840,
        "se": "dataforseo_trends"
      },
      "id": "11030829-1614-0573-0000-8fe703a460b1",
      "path": [
        "v3"
      ],
      "result": [
        {
          "datetime": "2026-11-03 08:29:19 +00:00",
          "items": [
            {
              "interests": [
                {
                  "keyword": "running shoes",
                  "values": [
                    {
                      "geo_id": null,
                      "geo_name": "Alabama",
                      "value": 48
                    }
                  ]
                }
              ],
              "interests_comparison": null,
              "keywords": [
                "running shoes"
              ],
              "position": 1,
              "type": "subregion_interests"
            }
          ],
          "items_count": 1,
          "keywords": [
            "running shoes"
          ],
          "language_code": null,
          "location_code": 2840,
          "type": "trends"
        }
      ],
      "result_count": 1,
      "status_code": 20000,
      "status_message": "Ok.",
      "time": "0.9086 sec."
    }
  ],
  "tasks_count": 1,
  "tasks_error": 0,
  "time": "1.0052 sec.",
  "version": "0.1.20261022"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `tasks[].result[].items[].interests[].keyword` | The keyword that the subregion values belong to. |
| `tasks[].result[].items[].interests[].values[].geo_name` | Name of the subregion, such as `Alabama`. |
| `tasks[].result[].items[].interests[].values[].value` | Interest score for the keyword in that subregion. Compare values within the same response. |
| `tasks[].result[].items[].interests[].values[].geo_id` | ID of the subregion. It is `null` in this response. |
| `tasks[].result[].items[].interests_comparison` | Comparison data between keywords. It is `null` in this response. |
| `tasks[].result[].items[].position` | Position of the item in the result list. |
| `tasks[].result[].items_count` | Number of items in the result. |
| `tasks[].result[].datetime` | Date and time of the result, in the format `2026-11-03 08:29:19 +00:00`. |
| `tasks[].result[].location_code / tasks[].result[].keywords` | The location and keywords the result was built for. They match the request. |
| `tasks[].status_code / tasks[].status_message` | Task status. `20000` with `Ok.` means the task succeeded. |

### Notes

- Results are in `tasks[].result`. Loop over `items[].interests[].values[]` to read each subregion.
- Use `location_code` `2840` for the United States. The sample response returns US state names in `geo_name`.
- The `language_code` field in the result is `null` for this request.

### Pricing

$0.0024 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live.json`](../../../../../../../catalog/models/dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/keywords_data/dataforseo_trends/subregion_interests/live
