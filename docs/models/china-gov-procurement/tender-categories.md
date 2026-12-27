# China Government Procurement Notice Categories API: pricing, parameters and code examples

`china-gov-procurement/tender-categories` · data API · China Government Procurement · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/china-government-procurement.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftender-categories#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List the procurement notice categories from China Government Procurement, including category codes and paging limits, with an optional limit parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "china-gov-procurement/tender-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('china-gov-procurement/tender-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("china-gov-procurement/tender-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "china-gov-procurement/tender-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/china-gov-procurement/tender-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This API returns the standard procurement notice categories available on the China Government Procurement platform. Each entry includes its code, Chinese title, paging limits, and supported jurisdictional scopes. The endpoint accepts an optional limit parameter to cap the number of returned categories.

### Use cases

- Identify category codes required for querying specific notice feeds such as public tenders or awards.
- Check supported administrative scopes such as central or local levels for each category.
- Retrieve paging parameters like page size and maximum pages to configure notice scrapers.
- Populate category selection filters in procurement monitoring interfaces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/china-gov-procurement/tender-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tender_categories",
  "count": 12,
  "platform": "cn_tender",
  "results": [
    {
      "category": "gkzb",
      "max_pages": 25,
      "name": "公开招标",
      "page_size": 20,
      "platform": "cn_tender",
      "scopes": [
        "local"
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of category entries returned in the response. |
| `results[].category` | Short code used to filter notices by this category in other endpoints. |
| `results[].name` | Chinese title of the procurement notice category. |
| `results[].max_pages` | Maximum page number accessible when requesting notices for this category. |
| `results[].page_size` | Number of notices returned per page for this category. |
| `results[].scopes[]` | Jurisdictional scope supported by the category, such as central or local. |
| `results[].platform` | Platform identifier for the category. |

### Notes

- Setting the limit parameter restricts the output to at most that number of records.
- Omitting limit returns all 12 available categories.
- The category field values serve as direct inputs for tender notice filtering endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/china-gov-procurement/tender-categories.json`](../../../catalog/models/china-gov-procurement/tender-categories.json) · Store page: https://www.sandbase.ai/model/china-gov-procurement/tender-categories
