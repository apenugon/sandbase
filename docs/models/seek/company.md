# SEEK Company Profile API: pricing, parameters and code examples

`seek/company` · data API · SEEK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/seek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=seek%2Fcompany#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Look up an employer profile on SEEK using a company identifier or page URL to retrieve company size, industry, review ratings, and overview text.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/company", "company_id": "432303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('seek/company', {'company_id': '432303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("seek/company", {
  "company_id": "432303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "seek/company", sandbase.Params{
	"company_id": "432303",
})
```

Same call via the path form: `POST /v1/api/seek/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_id` | string | yes | The company's numeric profile ID, the company_id from job_detail, or a company page link such as https://www.seek.com.au/companies/anz-432303.  |

## Details

This endpoint returns employer profile details from SEEK, including workforce size, industry category, average review rating, and profile description. It accepts a numeric company ID, a company identifier from job details, or a full SEEK company URL.

### Use cases

- Enrich internal organization records with employer size and industry classifications.
- Track employer review ratings and total review counts across industry competitors.
- Collect company descriptions and external careers links for recruitment research.
- Verify employer profile details extracted from job listing identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/seek/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "432303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's numeric profile ID, the company_id from job_detail, or a company page link such as https://www.seek.com.au/companies/anz-432303. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company",
  "platform": "seek",
  "results": {
    "company_size": "More than 10,000 employees",
    "id": "432303",
    "industry": "Banking & Credit",
    "name": "ANZ",
    "platform": "seek",
    "rating": 3.3,
    "rating_scale": 5,
    "review_count": 701,
    "shows_reviews": true,
    "slug": "anz-432303",
    "text": "We provide banking and financial products and services to millions of customers and operate in almost 30 markets.\n\nOur expertise, products and services make ...",
    "url": "https://www.seek.com.au/companies/anz-432303",
    "website_url": "https://www.anz.com.au/careers/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the company profile on SEEK. |
| `results.name` | The registered name of the employer. |
| `results.industry` | The primary industry sector assigned to the company. |
| `results.company_size` | The reported workforce size range of the company. |
| `results.rating` | The overall average employee rating score out of five. |
| `results.review_count` | The total count of submitted employee reviews. |
| `results.text` | The descriptive overview text shown on the employer profile. |
| `results.website_url` | The external website or careers page link provided by the employer. |

### Notes

- The company_id parameter accepts either a numeric ID or a full SEEK company URL.
- Company identifiers can be extracted from job detail responses.
- Employers without a dedicated SEEK profile page will not return profile records.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/seek/company.json`](../../../catalog/models/seek/company.json) · Store page: https://www.sandbase.ai/model/seek/company
