# Tokopedia Search Suggestions API: pricing, parameters and code examples

`tokopedia/search-suggestions` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fsearch-suggestions#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

Get autocomplete search suggestions, categories, and store recommendations matching a partial search query on Tokopedia.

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
  -d '{"model": "tokopedia/search-suggestions", "keyword": "iphone"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/search-suggestions', {'keyword': 'iphone'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tokopedia/search-suggestions", {
  "keyword": "iphone"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tokopedia/search-suggestions", sandbase.Params{
	"keyword": "iphone",
})
```

Same call via the path form: `POST /v1/api/tokopedia/search-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | What someone has typed so far, 1 to 100 characters, such as iphone.  |

## Details

This endpoint returns the search suggestions that appear as a user types into the Tokopedia search bar. It requires a partial query string and supports an optional limit to restrict the number of returned entries. Each result item provides the suggestion text, ranking position, suggestion category, and target URL.

### Use cases

- Power autocomplete drop-down menus within e-commerce discovery tools.
- Identify trending search phrases related to a target product or brand on Tokopedia.
- Track keyword ranking positions across Tokopedia search recommendations over time.
- Discover related product categories and shops associated with specific search terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/search-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "iphone"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | What someone has typed so far, 1 to 100 characters, such as iphone. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_suggestions",
  "count": 10,
  "platform": "tokopedia",
  "results": [
    {
      "collected_at": "2026-12-27T08:45:59+00:00",
      "image_url": "https://p16-uploadpedia-sg.tokopedia-static.net/tos-alisg-i-zxty12jeln-sg/31dd4f4a-9d1e-4449-bcf3-969167c6601c.png~tplv-zxty12jeln-origin-image.image",
      "is_ad": false,
      "keyword": "iphone 13",
      "platform": "tokopedia",
      "rank": 1,
      "suggestion_type": "keyword",
      "url": "https://www.tokopedia.com/search?navsource=home&q=iphone+13&source=universe&st=product"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of suggestion entries returned in the response. |
| `results[].keyword` | Suggested search phrase or entity name. |
| `results[].rank` | Numerical position of the recommendation in the suggestion list. |
| `results[].suggestion_type` | Classification of the suggestion, such as a keyword, shop, or category. |
| `results[].url` | Target web address for the search result or destination page. |
| `results[].is_ad` | Boolean flag indicating whether the suggestion is a sponsored advertisement. |
| `results[].image_url` | URL for the icon or image displayed beside the recommendation. |
| `results[].collected_at` | Timestamp indicating when the suggestion data was retrieved. |

### Notes

- The keyword parameter accepts a string between 1 and 100 characters in length.
- The limit parameter trims the output array to the specified count but does not fetch additional records beyond the default query output.
- Suggestions encompass distinct types, including direct search keywords, specific shops, and product categories.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/search-suggestions.json`](../../../catalog/models/tokopedia/search-suggestions.json) · Store page: https://www.sandbase.ai/model/tokopedia/search-suggestions
