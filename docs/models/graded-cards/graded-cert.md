# Graded Cards Certificate Lookup API: pricing, parameters and code examples

`graded-cards/graded-cert` · data API · Graded Cards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/graded-cards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=graded-cards%2Fgraded-cert#inspect)

**Price:** about $0.00338 per call · **Modes:** sync

Look up trading card details, grades, population counts, valuation estimates, and recent sales by certificate number and grading company.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00338**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "graded-cards/graded-cert", "certNumber": "0011562845", "gradingCompany": "BGS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('graded-cards/graded-cert', {'certNumber': '0011562845', 'gradingCompany': 'BGS'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("graded-cards/graded-cert", {
  "certNumber": "0011562845",
  "gradingCompany": "BGS"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "graded-cards/graded-cert", sandbase.Params{
	"certNumber": "0011562845",
	"gradingCompany": "BGS",
})
```

Same call via the path form: `POST /v1/api/graded-cards/graded-cert` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `certNumber` | string | yes | Certificate number printed on the slab label, digits only, e.g. 171634124. Keep any leading zeros: BGS numbers start with 00 (0011562845).  |
| `gradingCompany` | string | yes | The company that graded the slab. Required because the same number can exist at two graders (4272318 is both a PSA and an SGC cert). one of: `PSA`, `BGS`, `SGC`, `CGC` |

## Details

This endpoint returns normalized metadata, grades, population statistics, estimated market values, and recent marketplace sales for a single graded trading card slab. Queries require a certificate number and the grading company name. Results include subgrades and recent transactions linked to the exact slab when available.

### Use cases

- Verify card metadata and grade details from slab labels.
- Display estimated market values and price ranges on card inventory dashboards.
- Retrieve historical marketplace sales tied to a specific certificate number.
- Check population counts and subgrade scores for individual graded cards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/graded-cards/graded-cert" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"certNumber": "0011562845", "gradingCompany": "BGS"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `certNumber` | string | Yes | Certificate number printed on the slab label, digits only, e.g. 171634124. Keep any leading zeros: BGS numbers start with 00 (0011562845). |
| `gradingCompany` | string | Yes | The company that graded the slab. Required because the same number can exist at two graders (4272318 is both a PSA and an SGC cert). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "cardName": "1986 Fleer Michael Jordan #57",
    "cardNumber": "57",
    "category": "basketball",
    "certNumber": "0011562845",
    "certUrl": null,
    "grade": 9.5,
    "gradeLabel": "BGS 9.5",
    "gradingCompany": "BGS",
    "image": "https://onlyalt-images.s3.us-east-2.amazonaws.com/image/external/beckett/3022391/3022456/front_1.jpg",
    "lastSaleInGrade": {
      "marketplace": "fanatics",
      "price": 60000,
      "saleType": "AUCTION",
      "soldUtc": 1797552000,
      "url": "https://www.fanaticscollect.com/premier/5275ae06-e8ed-11f1-96bf-0a58a9feac02"
    },
    "populationInGrade": 549,
    "qualifier": null,
    "sales": [
      {
        "grade": "BGS 9.5",
        "image": "https://alt-images.b-cdn.net/public/96e2d396-225b-41f4-b2c9-c47971c802c1_1794494863155_1794507120963_front.png?height=auto&width=auto&quality=50",
        "marketplace": "alt",
        "matchedBy": "cert_field",
        "price": 67291.2,
        "saleId": "111ba809-dae1-475a-bf4f-78072efe3ea8",
        "saleType": "AUCTION",
        "shippingPrice": null,
        "soldUtc": 1795651200,
        "title": null,
        "url": "https://alt.xyz/itm/1052ff89-91c1-4cac-8f35-ce5d41dfe71a"
      }
    ],
    "salesInGrade": 500,
    "set": "Fleer",
    "subgrades": {
      "centering": 9.5,
      "corners": 9.5,
      "edges": 9.5,
      "surfaces": 9.5
    },
    "subject": "Michael Jordan",
    "value": 51698.68,
    "valueConfidence": 40,
    "valueHigh": 68526.23,
    "valueLow": 39003.36,
    "variety": null,
    "year": 1986
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.cardName` | Full name of the card, including year, set, player or character, and card number. |
| `data.grade` | Numerical grade assigned to the card. |
| `data.subgrades` | Scores for centering, corners, edges, and surfaces when available from the grader. |
| `data.populationInGrade` | Approximate number of cards graded at this level by the grading company. |
| `data.value` | Estimated market value of the card in the given grade. |
| `data.lastSaleInGrade.price` | Final recorded price of the most recent sale for any copy in this grade. |
| `data.sales[].price` | Recorded sale amount for a transaction tied to this exact certificate number. |
| `data.sales[].marketplace` | Platform where the certificate-matched transaction occurred. |
| `found` | Boolean indicating whether a record exists for the provided certificate and grading company. |

### Notes

- Leading zeros must be preserved in certificate numbers, particularly for BGS identifiers.
- The gradingCompany parameter only accepts PSA, BGS, SGC, or CGC.
- Exact-slab sales history only includes listings where the seller included the certificate number in the title.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00338 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/graded-cards/graded-cert.json`](../../../catalog/models/graded-cards/graded-cert.json) · Store page: https://www.sandbase.ai/model/graded-cards/graded-cert
