# XING Company Details API: pricing, parameters and code examples

`xing/company` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fcompany#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up company profile information on XING using a company slug or URL. Returns organization metadata such as industry, employee metrics, founding year, and office locations.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/company", "company": "sap"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/company', {'company': 'sap'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xing/company", {
  "company": "sap"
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
	result, err := c.Run(ctx, "xing/company", sandbase.Params{
		"company": "sap",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xing/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company` | string | yes | Accepts a company slug or full XING page URL (e.g., sap) for the XING company action. Resolution of arbitrary display names to a unique company is not guaranteed.  |

## Details

This endpoint retrieves public company profile data from XING using a company slug or page link. It requires a valid organization slug or full URL as input. The returned payload contains company overview details including employee counts, descriptions, and verified website links.

### Use cases

- Enriching CRM accounts with verified European enterprise headcounts and headquarters locations.
- Benchmarking competitor follower metrics and public platform summaries over time.
- Validating vendor registration details including official websites and founding years.
- Segmenting B2B sales prospects based on reported company size brackets and industry classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "sap"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | Accepts a company slug or full XING page URL (e.g., sap) for the XING company action. Resolution of arbitrary display names to a unique company is not guaranteed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company",
  "platform": "xing",
  "results": {
    "company_size": "10001+ employees",
    "description": "SAP ist einer der weltweit führenden Anbieter von Software für die Steuerung von Geschäftsprozessen und effektiven Lösungen zur Datenverarbeitung.\nUnsere Vis...",
    "employee_count": 1047,
    "follower_count": 44405,
    "founded_year": 1972,
    "id": "210.d5ee28",
    "industry": "Computer-Software",
    "locations": [
      "Walldorf, Deutschland"
    ],
    "logo_url": "https://www.xing.com/imagecache/public/scaled_original_image/eyJ1dWlkIjoiNjNkYTAxOTAtZjViYy00NTI3LWEzNzEtOWMxMWJhNDQ3MmM3IiwiYXBwX2NvbnRleHQiOiJlbnRpdHktcGFn...",
    "name": "SAP",
    "platform": "xing",
    "summary": "► Alles über SAP als Arbeitgeber: Informationen, Neuigkeiten, offene Stellen, Ansprechpersonen, Standorte und mehr",
    "url": "https://www.xing.com/pages/sap",
    "website": "https://sap.de"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Official name of the company. |
| `results.industry` | Primary industry classification for the organization. |
| `results.company_size` | Categorical bracket describing the organization's workforce size. |
| `results.employee_count` | Reported number of employees associated with the company. |
| `results.follower_count` | Total number of platform users following the company page. |
| `results.founded_year` | Four-digit calendar year when the organization was established. |
| `results.locations[]` | City and country of an office or headquarters location. |
| `results.website` | Primary external website URL for the company. |

### Notes

- The company parameter accepts either a unique page slug (e.g., 'sap') or a full XING URL.
- Arbitrary company display names are not guaranteed to resolve to a unique profile.
- Certain attributes such as follower counts, locations, and ratings are not present for all profiles.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/company.json`](../../../catalog/models/xing/company.json) · Store page: https://www.sandbase.ai/model/xing/company
