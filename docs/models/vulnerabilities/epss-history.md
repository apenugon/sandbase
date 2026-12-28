# Vulnerabilities EPSS Score History API: pricing, parameters and code examples

`vulnerabilities/epss-history` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-history#inspect)

**Price:** $0.039042 per run in this example (actual price may vary) · **Modes:** sync

Get daily Exploit Prediction Scoring System (EPSS) scores and percentiles for a specified CVE across the past 31 days.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.039042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.039042)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/epss-history", "cve_id": "CVE-2024-3094"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/epss-history', {'cve_id': 'CVE-2024-3094'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/epss-history", {
  "cve_id": "CVE-2024-3094"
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
	result, err := c.Run(ctx, "vulnerabilities/epss-history", sandbase.Params{
		"cve_id": "CVE-2024-3094",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/epss-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `cve_id` | string | yes | CVE ID such as CVE-2021-44228, or its nvd.nist.gov link. An ID with no record returns an empty result.  |

## Details

This endpoint returns daily EPSS scores and percentiles for a single Common Vulnerabilities and Exposures (CVE) identifier over the last 31 days, sorted with the newest date first. It requires a valid CVE ID or its National Vulnerability Database link as input. Callers can optionally restrict the number of returned daily entries.

### Use cases

- Track how the exploitation probability of a newly disclosed vulnerability changes over its first month.
- Supply historical exploit likelihood percentiles to automated vulnerability prioritization systems.
- Generate 30-day threat trend charts inside internal security reporting dashboards.
- Detect sudden rises in EPSS metrics following public proof-of-concept releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/epss-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cve_id": "CVE-2024-3094"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_id` | string | Yes | CVE ID such as CVE-2021-44228, or its nvd.nist.gov link. An ID with no record returns an empty result. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "epss_history",
  "count": 31,
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "EPSS scores provided by FIRST.org Exploit Prediction Scoring System (https://www.first.org/epss).",
      "collected_at": "2026-12-27T14:59:19+00:00",
      "cve_id": "CVE-2024-3094",
      "epss_percentile": 0.99809,
      "epss_score": 0.909,
      "license": "FIRST-EPSS-Public",
      "platform": "vulnerabilities",
      "rank": 1,
      "score_date": "2026-12-27",
      "source": "epss"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of daily score records returned in the response. |
| `results[].cve_id` | The standard CVE identifier associated with the score record. |
| `results[].score_date` | The calendar date for which the EPSS metrics were calculated. |
| `results[].epss_score` | The estimated probability of active exploitation in the wild, from 0.0 to 1.0. |
| `results[].epss_percentile` | The proportion of all scored vulnerabilities with equal or lower EPSS scores. |
| `results[].collected_at` | The UTC timestamp indicating when the score data was gathered. |
| `results[].attribution` | The required credit statement designating FIRST.org as the score source. |

### Notes

- Input accepts standard identifiers such as CVE-2024-3094 or direct nvd.nist.gov links.
- Providing a CVE identifier with no existing scoring history yields an empty results array.
- Setting the limit parameter restricts output to at most that number of days, up to a maximum of 31.

### Pricing

$0.039042 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/epss-history.json`](../../../catalog/models/vulnerabilities/epss-history.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/epss-history
