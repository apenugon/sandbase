# DataForSEO Google Bulk Traffic Estimation API: pricing, parameters and code examples

`dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fbulk_traffic_estimation%2Flive#inspect)

**Price:** variable (reference: $0.01224) · **Modes:** sync

Estimate monthly organic and paid traffic for up to 100 domains, subdomains or URLs in Google by location and language.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.01224**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fbulk_traffic_estimation%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fdataforseo_labs%2Fgoogle%2Fbulk_traffic_estimation%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live", "targets": ["openai.com", "anthropic.com"], "location_code": 2840, "language_code": "en"}'
```

**Python** ([sdk/python](../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live', {'targets': ['openai.com', 'anthropic.com'], 'location_code': 2840, 'language_code': 'en'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live", {
  "targets": [
    "openai.com",
    "anthropic.com"
  ],
  "location_code": 2840,
  "language_code": "en"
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
	result, err := c.Run(ctx, "dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live", sandbase.Params{
		"targets": []any{"openai.com", "anthropic.com"},
		"location_code": 2840,
		"language_code": "en",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `targets` | array |  |   |
| `language_code` | string |  |   |
| `location_code` | integer |  |   |

## Details

Returns estimated monthly organic and paid search traffic for a list of domains, subdomains or URLs on Google. Send up to 100 `targets` with a `location_code` and a `language_code`.

### Use cases

- Compare the estimated organic traffic of several competitor domains in one call.
- Check whether a domain buys paid search traffic by reading its paid keyword count and traffic value.
- Rank a list of prospect sites by estimated search traffic before outreach.
- Track how a set of domains differs between locations by repeating the call with another `location_code`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["openai.com", "anthropic.com"], "location_code": 2840, "language_code": "en"}'
```

The result is returned in `outputs[0]`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language_code` | string | No |  |
| `location_code` | integer | No |  |
| `targets` | array | No |  |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "status_code": 20000,
  "status_message": "Ok.",
  "tasks": [
    {
      "data": {
        "api": "dataforseo_labs",
        "function": "bulk_traffic_estimation",
        "language_code": "en",
        "location_code": 2840,
        "se_type": "google",
        "targets": [
          "openai.com"
        ]
      },
      "id": "11030828-2190-0391-0000-28e0759fdf73",
      "path": [
        "v3"
      ],
      "result": [
        {
          "items": [
            {
              "metrics": {
                "featured_snippet": null,
                "local_pack": null,
                "organic": {
                  "count": 322762,
                  "etv": 18608008.67582856
                },
                "paid": {
                  "count": 40,
                  "etv": 422.7895669937134
                }
              },
              "se_type": "google",
              "target": "openai.com"
            }
          ],
          "items_count": 2,
          "language_code": "en",
          "location_code": 2840,
          "se_type": "google",
          "total_count": 2
        }
      ],
      "result_count": 1,
      "status_code": 20000,
      "status_message": "Ok.",
      "time": "0.2070 sec."
    }
  ],
  "tasks_count": 1,
  "tasks_error": 0,
  "time": "0.2155 sec.",
  "version": "0.1.20261022"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `tasks[].result[].items[].target` | The domain, subdomain or URL that the metrics describe. Match it to the value you sent in `targets`. |
| `tasks[].result[].items[].metrics.organic.count` | Number of organic results counted for the target, such as `322762` for `openai.com`. |
| `tasks[].result[].items[].metrics.organic.etv` | Estimated traffic value (`etv`) of the target's organic results. Use it to compare targets with each other. |
| `tasks[].result[].items[].metrics.paid.count` | Number of paid results counted for the target. A value of `0` means no paid results were found. |
| `tasks[].result[].items[].metrics.paid.etv` | Estimated traffic value (`etv`) of the target's paid results. |
| `tasks[].result[].items[].metrics.featured_snippet / tasks[].result[].items[].metrics.local_pack` | Metrics for featured snippet and local pack results. They are `null` when none apply to the target. |
| `tasks[].result[].items_count / tasks[].result[].total_count` | Number of items in the result and total number of items available. Both are `2` for the two targets in this request. |
| `tasks[].result[].location_code / tasks[].result[].language_code` | The location and language the estimate was calculated for. |

### Notes

- Pass `targets` as an array of up to 100 strings. Each string can be a domain, a subdomain or a URL.
- Use `location_code` `2840` with `language_code` `en` for the example request. Other location codes select other markets.
- Results come back in `tasks[].result[].items[]`, one item per target. Read `tasks[].status_code` to confirm the task succeeded (`20000` means OK).

### Pricing

Billed at the actual cost of each call, about $0.01224 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live.json`](../../../../../../../catalog/models/dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/dataforseo_labs/google/bulk_traffic_estimation/live
