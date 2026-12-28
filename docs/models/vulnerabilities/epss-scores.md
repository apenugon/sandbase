# Vulnerabilities EPSS Scores API: pricing, parameters and code examples

`vulnerabilities/epss-scores` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-scores#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

Look up Exploit Prediction Scoring System (EPSS) scores and percentiles for an array of up to 50 CVE identifiers.

## Pricing

- Depends on parameters (`params.targets`).

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249 * Math.max(1.0, len(params.targets ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-scores#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-scores#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/epss-scores", "targets": ["CVE-2021-44228", "CVE-2024-3094"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/epss-scores', {'targets': ['CVE-2021-44228', 'CVE-2024-3094']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/epss-scores", {
  "targets": [
    "CVE-2021-44228",
    "CVE-2024-3094"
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
	result, err := c.Run(ctx, "vulnerabilities/epss-scores", sandbase.Params{
		"targets": []any{"CVE-2021-44228", "CVE-2024-3094"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/epss-scores` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Which day's scores to read, YYYY-MM-DD, not before 2021-04-14. Leave it out for the latest day.  |
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `targets` | array | yes | Up to 50 different CVE IDs, as an array. Each CVE is charged; those without a score are listed in missed and not charged.  |

## Details

This endpoint returns Exploit Prediction Scoring System (EPSS) probability scores and percentiles for specified vulnerability IDs. Pass an array of up to 50 CVE identifiers along with an optional historical date. When omitted, the endpoint delivers scores for the most recent day on record.

### Use cases

- Prioritize vulnerability remediation queues based on exploit likelihood scores.
- Track historical exploit probability changes for specific CVEs across distinct dates.
- Filter software dependencies by percentile rank to highlight critical exposures.
- Incorporate exploit probability indicators into internal security triage workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/epss-scores" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["CVE-2021-44228", "CVE-2024-3094"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `targets` | array<string> | Yes | Up to 50 different CVE IDs, as an array. Each CVE is charged; those without a score are listed in missed and not charged. |
| `date` | string | No | Which day's scores to read, YYYY-MM-DD, not before 2021-04-14. Leave it out for the latest day. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "epss_scores",
  "count": 2,
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "EPSS scores provided by FIRST.org Exploit Prediction Scoring System (https://www.first.org/epss).",
      "collected_at": "2026-12-27T14:59:19+00:00",
      "cve_id": "CVE-2021-44228",
      "epss_percentile": 1,
      "epss_score": 0.99999,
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
| `count` | The total number of vulnerability score records returned in the response. |
| `results[].cve_id` | The standard Common Vulnerabilities and Exposures identifier. |
| `results[].epss_score` | The probability score estimating the likelihood of exploitation activity. |
| `results[].epss_percentile` | The relative percentile rank of the score compared to all other scored vulnerabilities. |
| `results[].score_date` | The date associated with the generated EPSS score in YYYY-MM-DD format. |
| `results[].rank` | The position of the record within the output list. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the score data was gathered. |
| `results[].attribution` | The required attribution text credit for the score provider. |

### Notes

- The targets array accepts up to 50 distinct CVE identifiers per request.
- The date parameter must follow the YYYY-MM-DD format and cannot precede 2021-04-14.
- Queried identifiers that do not possess an active score are excluded from the results array.

### Pricing

$0.001249 per item in `targets`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/epss-scores.json`](../../../catalog/models/vulnerabilities/epss-scores.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/epss-scores
