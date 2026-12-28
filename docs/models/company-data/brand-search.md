# Company Data Brand Search API: pricing, parameters and code examples

`company-data/brand-search` · data API · Company Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-data%2Fbrand-search#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Search for company brands and websites using a brand name, domain, or partial text prefix.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=10 | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(10.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-data%2Fbrand-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-data%2Fbrand-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-data/brand-search", "keyword": "Stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-data/brand-search', {'keyword': 'Stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-data/brand-search", {
  "keyword": "Stripe"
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
	result, err := c.Run(ctx, "company-data/brand-search", sandbase.Params{
		"keyword": "Stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-data/brand-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. default `10`; range 1–10 |
| `keyword` | string | yes | search: a one-sentence description of the companies to find, up to 500 characters, such as payment infrastructure companies in Ireland. brand_search: a brand name, domain or the first letters of either, up to 100…  |

## Details

This endpoint returns matching company profiles based on a brand name or website domain. Each result provides core profile details including official company name, primary domain, overview description, and logo. The search requires a keyword query and accepts an optional limit parameter.

### Use cases

- Populate company logos and website domains during user onboarding.
- Enrich customer account records with standardized brand names and descriptions.
- Autocomplete company names within search bars and web forms.
- Verify company domains and localized headquarters country codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-data/brand-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Stripe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | search: a one-sentence description of the companies to find, up to 500 characters, such as payment infrastructure companies in Ireland. brand_search: a brand name, domain or the first letters of either, up to 100 characters, such as notion or nik. |
| `limit` | integer | No | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "brand_search",
  "count": 1,
  "platform": "company_data",
  "results": [
    {
      "confidence": "high",
      "country": "US",
      "description": "Stripe is a financial services platform that helps all types of businesses accept payments, build flexible billing models, and manage money movement.",
      "domain": "stripe.com",
      "language": "en",
      "logo_url": "https://commons.wikimedia.org/wiki/Special:FilePath/Stripe_Logo%2C_revised_2016.svg",
      "name": "Stripe",
      "platform": "company_data"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of brand profiles returned in the response. |
| `results[].name` | The official name of the brand or company. |
| `results[].domain` | The primary web domain associated with the company. |
| `results[].description` | A summary describing the company's business activities. |
| `results[].confidence` | The confidence rating indicating the quality of the search match. |
| `results[].country` | The two-letter country code where the company is located. |
| `results[].logo_url` | The direct web address for the company's logo image. |
| `results[].language` | The primary language code associated with the brand profile. |

### Notes

- The keyword parameter accepts brand names, domains, or starting letters up to 100 characters.
- The limit parameter controls the number of results, accepting values from 1 to 10 with a default of 10.
- Attributes such as logo_url, country, language, and confidence may be omitted when data is unavailable.
- Queries often return only the single best-matching brand result even when a higher limit is requested.

### Pricing

$0.001 per block of 10 rows: the default 10 rows cost $0.001, up to 10 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-data/brand-search.json`](../../../catalog/models/company-data/brand-search.json) · Store page: https://www.sandbase.ai/model/company-data/brand-search
