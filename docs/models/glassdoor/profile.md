# Glassdoor Company Overview API: pricing, parameters and code examples

`glassdoor/profile` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/glassdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=glassdoor%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up company profiles, industry categories, competitor lists, and platform section links using a Glassdoor company overview or reviews URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/profile", "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/profile', {'url': 'https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("glassdoor/profile", {
  "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"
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
	result, err := c.Run(ctx, "glassdoor/profile", sandbase.Params{
		"url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/glassdoor/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A full Glassdoor company Overview or Reviews URL that preserves the company slug and its E or IE numeric identifier. The profile, reviews, salaries, interviews, and jobs actions are scoped to that company; a single job…  |

## Details

This endpoint returns organization metadata from a company page on Glassdoor. It accepts a standard Glassdoor company overview or reviews link containing the company identifier. Output data includes corporate headquarters, founding year, reported revenue, employee counts, and links to associated reviews, jobs, and salaries.

### Use cases

- Enrich internal company directories with verified headquarters, size, and industry classifications.
- Identify market peers by extracting listed competitor names.
- Gather section links for interviews, salaries, and job openings for targeted scraping workflows.
- Verify organization operational details such as founding year and revenue scale.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A full Glassdoor company Overview or Reviews URL that preserves the company slug and its E or IE numeric identifier. The profile, reviews, salaries, interviews, and jobs actions are scoped to that company; a single job URL is not a company identifier. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "glassdoor",
  "results": {
    "company_id": 9079,
    "competitors": [
      "Microsoft"
    ],
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a h...",
    "founded_year": 1998,
    "headquarters": "Mountain View, CA",
    "industry": "Internet & Web Services",
    "interviews_url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm",
    "jobs_url": "https://www.glassdoor.com/Jobs/Google-Jobs-E9079.htm",
    "logo_url": "https://media.glassdoor.com/sqls/9079/google-squarelogo-1441130773284.png",
    "name": "Google Inc.",
    "platform": "glassdoor",
    "revenue": "$10+ billion (USD)",
    "reviews_url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
    "salaries_url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
    "short_name": "Google",
    "size": "10000+ Employees",
    "stock_symbol": "GOOG",
    "type": "Company - Public",
    "website": "https://goo.gle/4ehVuXi"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.company_id` | The unique numeric identifier assigned to the company on Glassdoor. |
| `results.name` | The full display name of the company. |
| `results.competitors[]` | A direct market competitor listed on the company profile. |
| `results.description` | The official overview summary provided on the company page. |
| `results.headquarters` | The city and state or country of the main corporate office. |
| `results.industry` | The business sector or industry classification for the organization. |
| `results.revenue` | The estimated or reported annual revenue tier of the business. |
| `results.size` | The estimated employee headcount bracket. |
| `results.stock_symbol` | The public exchange stock ticker symbol, when applicable. |
| `results.website` | The official external website address of the company. |

### Notes

- The input URL must be a full company Overview or Reviews URL containing the company slug and an E or IE numeric identifier.
- Individual job posting URLs cannot be used as company identifiers.
- Optional fields such as stock_symbol, competitors, cover_photo_url, jobs_url, salaries_url, and interviews_url may be omitted if not present on the profile.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/profile.json`](../../../catalog/models/glassdoor/profile.json) · Store page: https://www.sandbase.ai/model/glassdoor/profile
