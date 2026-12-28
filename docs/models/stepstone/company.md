# StepStone Company Profile Details API: pricing, parameters and code examples

`stepstone/company` · data API · StepStone · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stepstone.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stepstone%2Fcompany#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Fetch company profile details from StepStone using a company page URL, slug, or company identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepstone/company", "company": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stepstone/company', {'company': 'https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stepstone/company", {
  "company": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html"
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
	result, err := c.Run(ctx, "stepstone/company", sandbase.Params{
		"company": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stepstone/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string |  | Which site a bare number or short name belongs to: stepstone.de (default) or stepstone.at. A link already says it.  |
| `company` | string | yes | The company page link, the company_url from search or job_detail, or its short name with the number, such as lekker-energie-gmbh-19266.  |

## Details

This endpoint returns organization metadata from StepStone, including physical address, branding assets, and active job counts. It accepts a full company URL or a company slug identifier along with an optional domain parameter. You can use values extracted from StepStone search results or job posting details.

### Use cases

- Enrich company profiles in applicant tracking and recruitment databases.
- Monitor active job opening volumes across competitor organizations.
- Verify employer office addresses and corporate entity naming.
- Collect company logo URLs for employer directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stepstone/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The company page link, the company_url from search or job_detail, or its short name with the number, such as lekker-energie-gmbh-19266. |
| `domain` | string | No | Which site a bare number or short name belongs to: stepstone.de (default) or stepstone.at. A link already says it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company",
  "platform": "stepstone",
  "results": {
    "address": "Invalidenstraße 17a, Berlin",
    "domain": "stepstone.de",
    "id": "19266",
    "is_parent_company": false,
    "logo_url": "https://recruit.stepstone.com/media-library/logo/ba039581-5b8a-5e2d-95f8-83a4191e26fb.png",
    "name": "lekker Energie GmbH",
    "open_job_count": 4,
    "platform": "stepstone",
    "slug": "lekker-energie-gmbh-19266",
    "url": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier assigned to the company on StepStone. |
| `results.name` | Full registered name of the employer or company. |
| `results.slug` | URL-friendly name and identifier segment used in StepStone profile links. |
| `results.address` | Physical street address and city of the company. |
| `results.logo_url` | Direct URL linking to the company logo image asset. |
| `results.open_job_count` | Total count of active job listings associated with the company and its group. |
| `results.is_parent_company` | Boolean flag indicating whether the entity acts as a parent organization. |
| `results.domain` | StepStone regional site domain where the profile is hosted. |
| `results.url` | Direct canonical link to the company profile page on StepStone. |

### Notes

- Accepts a full profile link, a company URL from search/detail endpoints, or a bare slug identifier like lekker-energie-gmbh-19266.
- The domain parameter defaults to stepstone.de when supplying a bare identifier, but can be set to stepstone.at.
- Passing a complete URL overrides the domain parameter automatically.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stepstone/company.json`](../../../catalog/models/stepstone/company.json) · Store page: https://www.sandbase.ai/model/stepstone/company
