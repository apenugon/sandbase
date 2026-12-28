# XING Job Details API: pricing, parameters and code examples

`xing/job-detail` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fjob-detail#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieves comprehensive information about a specific XING job posting using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fjob-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fjob-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/job-detail", "url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/job-detail', {'url': 'https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xing/job-detail", {
  "url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"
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
	result, err := c.Run(ctx, "xing/job-detail", sandbase.Params{
		"url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xing/job-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target XING URL. The job_detail action requires a /jobs/ link, while the profile action requires a /profile/ link; these object types cannot be used interchangeably.  |

## Details

This endpoint extracts structured job vacancy data from a specified XING job URL. It returns details such as job title, company name, employment type, location, and salary ranges. Note that certain fields like remote work options, keywords, and apply links appear only when present on the original listing.

### Use cases

- Track hiring trends and active job openings for specific target companies.
- Aggregate employment requirements and qualifications across the DACH region.
- Extract structured salary benchmarks for specific professional disciplines.
- Sync external job listings into internal applicant and lead tracking systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/job-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target XING URL. The job_detail action requires a /jobs/ link, while the profile action requires a /profile/ link; these object types cannot be used interchangeably. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "job_detail",
  "platform": "xing",
  "results": {
    "career_level": "Mit Berufserfahrung",
    "company": "Leuchtmehr GmbH",
    "company_size": "1-10 Mitarbeitende",
    "company_url": "https://www.xing.com/pages/leuchtmehr-gmbh",
    "country": "DE",
    "description": "Ihr neuer Arbeitgeber\nMöchten Sie Ihre Karriere aktiv gestalten und dabei in einem motivierenden Umfeld arbeiten? In Ihrem neuen Job im Raum Bietigheim-Bissi...",
    "discipline": "IT und Softwareentwicklung",
    "employment_type": "Full-time",
    "id": "159497530.f345d1",
    "industry": "Industrie und Maschinenbau",
    "keywords": [
      "sap"
    ],
    "language": "de",
    "location": "Bietigheim-Bissingen, Baden-Württemberg, DE",
    "platform": "xing",
    "posted_at": "2026-12-02T08:40:28+00:00",
    "remote_option": "PARTLY_REMOTE",
    "salary_currency": "EUR",
    "salary_max": 95000,
    "salary_min": 70000,
    "title": "Senior Berater SAP MM / WM (m/w/d)",
    "url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530",
    "valid_through": "2027-01-01T08:40:34+00:00"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Indicates the specific operation performed by the endpoint. |
| `platform` | Identifies the source platform of the listing. |
| `results.company` | The name of the hiring organization. |
| `results.description` | The complete text of the job description and requirements. |
| `results.employment_type` | The type of employment offered, such as full-time or part-time. |
| `results.keywords[]` | Relevant tags and skill keywords associated with the vacancy. |
| `results.posted_at` | The ISO timestamp representing when the job was posted. |
| `results.remote_option` | The remote work arrangement permitted by the employer. |
| `results.salary_max` | The upper bound of the expected salary range. |
| `results.title` | The job position title. |

### Notes

- The url parameter must point to a valid XING job path containing /jobs/ rather than a /profile/ link.
- Fields such as remote_option, apply_url, keywords, language, and kununu_rating are omitted if not provided in the original listing.
- All date and time values follow ISO 8601 formatting.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/job-detail.json`](../../../catalog/models/xing/job-detail.json) · Store page: https://www.sandbase.ai/model/xing/job-detail
