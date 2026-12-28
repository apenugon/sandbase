# StepStone Job Details API: pricing, parameters and code examples

`stepstone/job-detail` · data API · StepStone · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stepstone.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stepstone%2Fjob-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up full job posting details from StepStone Germany or Austria using a job ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fjob-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fjob-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepstone/job-detail", "url": "14670179"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stepstone/job-detail', {'url': '14670179'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stepstone/job-detail", {
  "url": "14670179"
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
	result, err := c.Run(ctx, "stepstone/job-detail", sandbase.Params{
		"url": "14670179",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stepstone/job-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A job link on the German or Austrian site, ending in -inline.html, or just the job number, the id from search, such as 14670179.  |
| `domain` | string |  | Which site a bare number or short name belongs to: stepstone.de (default) or stepstone.at. A link already says it.  |

## Details

This endpoint retrieves comprehensive job posting information from StepStone Germany and Austria, including role descriptions, location coordinates, company profiles, and salary estimates. It accepts either a direct job URL or a numeric job ID paired with the target country domain. Expired listings yield an empty results object.

### Use cases

- Extract full job descriptions and requirements for competitive recruitment analysis.
- Track compensation benchmarks across industries using reported or estimated salary ranges.
- Map employment opportunities geographically using latitude and longitude coordinates.
- Monitor company hiring activity by tracking listings associated with specific employer profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stepstone/job-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "14670179"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A job link on the German or Austrian site, ending in -inline.html, or just the job number, the id from search, such as 14670179. |
| `domain` | string | No | Which site a bare number or short name belongs to: stepstone.de (default) or stepstone.at. A link already says it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "job_detail",
  "platform": "stepstone",
  "results": {
    "company_logo_url": "https://recruit.stepstone.com/media-library/87bdc85c-bb8f-11ee-b1de-293fc2ca4727/logo/5739cfb5-e0d1-4688-b007-fe13f3683a9e.png",
    "company_name": "Solargie GmbH",
    "company_slug": "solargie-gmbh-353736",
    "company_url": "https://www.stepstone.de/cmp/de/Solargie-GmbH-353736/jobs.html",
    "country_code": "DE",
    "domain": "stepstone.de",
    "employment_type": "PART_TIME",
    "expires_at": "2029-07-15T18:12:52+00:00",
    "id": "14670179",
    "industry": "Buchhaltung, Buchhaltung-Buchhaltung",
    "is_direct_apply": true,
    "is_salary_estimated": true,
    "latitude": 50.293056,
    "location": "Neu-Anspach, DE",
    "longitude": 8.508889,
    "platform": "stepstone",
    "posted_at": "2026-12-21T20:03:03+00:00",
    "salary": "42.000 - 52.000 EUR / Jahr (geschätzt)",
    "salary_currency": "EUR",
    "salary_max": 52000,
    "salary_min": 42000,
    "salary_period": "year",
    "text": "Einleitung\n\nDie Solargie GmbH ist Fachbetrieb für Photovoltaik, Batteriespeicher, Wärmepumpen, Klimaanlagen und Ladeinfrastruktur.\nAufgaben\n\nLaufende Finanzb...",
    "text_html": "<h4>Einleitung</h4>\nDie Solargie GmbH ist Fachbetrieb für Photovoltaik, Batteriespeicher, Wärmepumpen, Klimaanlagen und Ladeinfrastruktur.\n<h4>Aufgaben</h4>\n...",
    "title": "Buchhalter/in",
    "url": "https://www.stepstone.de/stellenangebote--Buchhalter-in-Neu-Anspach-Solargie-GmbH--14670179-inline.html"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numerical identifier for the job listing. |
| `results.title` | The official title of the job posting. |
| `results.company_name` | The name of the hiring organization. |
| `results.employment_type` | The work arrangement classification, such as PART_TIME or FULL_TIME. |
| `results.location` | The city and country code of the workplace. |
| `results.latitude` | The geographic latitude coordinate of the job location. |
| `results.is_salary_estimated` | Indicates whether the salary figures are estimated by the platform rather than provided directly by the employer. |
| `results.expires_at` | The ISO 8601 timestamp indicating when the job listing will expire. |
| `results.text` | The plain-text version of the full job description. |

### Notes

- Accepts either a full job URL ending in -inline.html or a standalone numeric job ID.
- Set the domain parameter to stepstone.at for Austrian postings or stepstone.de for German postings when providing only a job ID.
- Expired job postings return an empty results object.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stepstone/job-detail.json`](../../../catalog/models/stepstone/job-detail.json) · Store page: https://www.sandbase.ai/model/stepstone/job-detail
