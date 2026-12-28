# Vulnerabilities Top EPSS CVE Scores API: pricing, parameters and code examples

`vulnerabilities/epss-top` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fepss-top#inspect)

**Price:** $0.025188 per run in this example (actual price may vary) · **Modes:** sync

List Common Vulnerabilities and Exposures (CVEs) with the highest Exploit Prediction Scoring System (EPSS) scores for a given calendar date or the most recent day.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-top#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fepss-top#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/epss-top"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/epss-top', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/epss-top", {});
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
	result, err := c.Run(ctx, "vulnerabilities/epss-top", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/epss-top` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Which day's scores to read, YYYY-MM-DD, not before 2021-04-14. Leave it out for the latest day.  |
| `min_score` | string |  | Lowest EPSS score to include, from 0 to 0.9999. Leave it out for 0.9.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns vulnerability records ordered by their EPSS probability scores at 20 items per page. Users can query the latest available scores or specify a historical date alongside a minimum score threshold. Each entry contains the CVE identifier, probability score, percentile rank, and daily position.

### Use cases

- Prioritize security patching queues around vulnerabilities with the highest probability of active exploitation.
- Track daily shifts in vulnerability exploit likelihood by inspecting records for specific calendar dates.
- Filter vulnerability scanner alerts to surface CVEs meeting or exceeding custom score thresholds.
- Benchmark internal security assessments against globally ranked daily threat probabilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/epss-top" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Which day's scores to read, YYYY-MM-DD, not before 2021-04-14. Leave it out for the latest day. |
| `min_score` | string | No | Lowest EPSS score to include, from 0 to 0.9999. Leave it out for 0.9. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "epss_top",
  "count": 20,
  "next_page_token": "pt1.G-KrVMvHSYmMNm9mAgk3Sq_v-vJQTkFhAGqiyPnxKqQgHLuoOF0AClnJq8XSoSxuIqOPqbi4pGtjHgdwuqEhh7eBW31dpV8gY0-YV9tUsX5wosbU73w8Pl5qXw-nUoaB9m3nH9vZ-LF5IDPa-GqZZu6H9...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "EPSS scores provided by FIRST.org Exploit Prediction Scoring System (https://www.first.org/epss).",
      "collected_at": "2026-12-27T14:59:20+00:00",
      "cve_id": "CVE-2026-48282",
      "epss_percentile": 0.99958,
      "epss_score": 0.99818,
      "license": "FIRST-EPSS-Public",
      "platform": "vulnerabilities",
      "rank": 1,
      "score_date": "2026-12-27",
      "source": "epss",
      "total_count": 882
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of vulnerability records returned in the current response page. |
| `next_page_token` | Opaque cursor string passed to retrieve the next page of results. |
| `pagination.has_more` | Boolean indicator showing whether additional result pages remain. |
| `results[].cve_id` | Standard Common Vulnerabilities and Exposures identifier assigned to the flaw. |
| `results[].epss_score` | Calculated probability of the vulnerability being exploited, ranging from 0 to 1. |
| `results[].epss_percentile` | Relative percentile ranking of the CVE score compared to all other scored vulnerabilities. |
| `results[].rank` | Numerical position of the CVE sorted from highest to lowest score for the day. |
| `results[].score_date` | Calendar date in YYYY-MM-DD format on which the evaluation was conducted. |

### Notes

- The date parameter accepts YYYY-MM-DD values on or after 2021-04-14 and defaults to the latest available day when omitted.
- The min_score filter defaults to 0.9 and accepts string values between 0 and 0.9999.
- To paginate, provide the next_page_token value as page_token while leaving all other request parameters unchanged.
- The final page of results omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.025188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/epss-top.json`](../../../catalog/models/vulnerabilities/epss-top.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/epss-top
