# G2 Vendor Details API: pricing, parameters and code examples

`g2/vendor` · data API · G2 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/g2.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=g2%2Fvendor#inspect)

**Price:** about $0.00213 per call · **Modes:** sync

Look up G2 seller profile information, overall ratings, and listed products using a vendor slug or URL.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00213**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "g2/vendor", "vendor": "salesforce"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('g2/vendor', {'vendor': 'salesforce'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("g2/vendor", {
  "vendor": "salesforce"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "g2/vendor", sandbase.Params{
	"vendor": "salesforce",
})
```

Same call via the path form: `POST /v1/api/g2/vendor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vendor` | string | yes | G2 seller slug or URL (e.g. salesforce or https://www.g2.com/sellers/salesforce).  |

## Details

This API retrieves company-level metadata from G2, including overall review scores, product counts, headquarters location, and founding year. It also returns a list of products associated with the seller along with individual review metrics. The request requires either a G2 vendor slug or a complete seller profile URL.

### Use cases

- Analyze vendor performance by tracking aggregate ratings and review totals across software catalogs.
- Enrich company records in internal databases with verified founding years, headquarters, and official websites.
- Map competitor product portfolios and category footprints across the B2B software ecosystem.
- Assess vendor maturity and market presence during procurement evaluations using review volumes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/g2/vendor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vendor": "salesforce"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vendor` | string | Yes | G2 seller slug or URL (e.g. salesforce or https://www.g2.com/sellers/salesforce). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "categoryCount": 178,
    "description": "Salesforce is a customer relationship management solution that brings customers and companies together. It's one integrated CRM platform that gives all your ...",
    "founded": 1999,
    "headquarters": "San Francisco, CA",
    "name": "Salesforce",
    "productCount": 34,
    "products": [
      {
        "description": "Slack brings all your communication together in one place. It’s real-time messaging, archiving and search for modern teams.",
        "name": "Slack",
        "reviewCount": 40921,
        "slug": "slack"
      }
    ],
    "rating": 4.4,
    "reviewCount": 110388,
    "slug": "salesforce",
    "url": "https://www.g2.com/sellers/salesforce",
    "website": "https://www.salesforce.com/"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.name` | Name of the software vendor. |
| `data.rating` | Average user rating across all products listed by the vendor. |
| `data.reviewCount` | Total count of reviews submitted across all products by this vendor. |
| `data.productCount` | Number of distinct products listed under this vendor profile. |
| `data.categoryCount` | Number of G2 software categories the vendor operates within. |
| `data.headquarters` | City and state or country of the company headquarters. |
| `data.founded` | Year the vendor was established. |
| `data.products[].name` | Title of an individual product owned by the vendor. |
| `data.products[].reviewCount` | Total number of user reviews for the specific product. |
| `found` | Boolean indicating whether the vendor profile was located. |

### Notes

- The vendor parameter accepts either a bare slug or a full G2 seller URL.
- The found field indicates false when the requested vendor slug does not match an existing profile.
- Product lists include summary metrics such as individual review counts and URL slugs for deeper lookup.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00213 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/g2/vendor.json`](../../../catalog/models/g2/vendor.json) · Store page: https://www.sandbase.ai/model/g2/vendor
