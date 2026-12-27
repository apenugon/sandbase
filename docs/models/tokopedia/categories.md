# Tokopedia Category Tree API: pricing, parameters and code examples

`tokopedia/categories` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fcategories#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List Tokopedia top-level and second-level product categories, optionally filtered by keyword or parent category identifier.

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
  -d '{"model": "tokopedia/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tokopedia/categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tokopedia/categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tokopedia/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names.  |
| `parent_id` | string |  | A top-level category number such as 65, the id on categories rows; returns only its second level.  |

## Details

This endpoint returns the Tokopedia category hierarchy, including level-one categories and their nested children. Users can query the entire category tree or filter results using a specific category identifier or search term. The response provides all matching category data in a single call without pagination.

### Use cases

- Map internal product taxonomies to standard Tokopedia category structures.
- Look up category identifiers and web URLs for catalog navigation.
- Retrieve all subcategories that belong to a specific top-level department.
- Search for category names matching specific merchandise terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names. |
| `parent_id` | string | No | A top-level category number such as 65, the id on categories rows; returns only its second level. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 29,
  "platform": "tokopedia",
  "results": [
    {
      "child_count": 1,
      "children": [
        {
          "id": "7735",
          "name": "Voucher",
          "url": "https://www.tokopedia.com/p/virtual-products/voucher"
        }
      ],
      "collected_at": "2026-12-27T08:45:49+00:00",
      "id": "5762",
      "level": 1,
      "name": "Virtual Products",
      "platform": "tokopedia",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of category entries returned in the response. |
| `results[].id` | Unique identifier for the top-level category. |
| `results[].name` | Name of the top-level category. |
| `results[].level` | Depth level of the category in the hierarchy. |
| `results[].child_count` | Number of second-level child categories nested under this category. |
| `results[].rank` | Display order rank of the category. |
| `results[].children[].id` | Unique identifier for the child category. |
| `results[].children[].name` | Name of the child category. |
| `results[].children[].url` | Web address for the child category page on Tokopedia. |

### Notes

- This endpoint does not support pagination and returns all available categories at once.
- Set parent_id to a category identifier to isolate only its direct child categories.
- The limit parameter restricts the maximum count of returned categories to the specified integer.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/categories.json`](../../../catalog/models/tokopedia/categories.json) · Store page: https://www.sandbase.ai/model/tokopedia/categories
