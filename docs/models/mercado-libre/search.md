# Mercado Libre Product Search API: pricing, parameters and code examples

`mercado-libre/search` · data API · Mercado Libre · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mercado-libre.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mercado-libre%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Mercado Libre marketplace listings to retrieve organic product results, pricing details, seller names, ratings, and filter criteria.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mercado-libre%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mercado-libre%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercado-libre/search", "q": "iphone"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mercado-libre/search', {'q': 'iphone'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mercado-libre/search", {
  "q": "iphone"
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
	result, err := c.Run(ctx, "mercado-libre/search", sandbase.Params{
		"q": "iphone",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mercado-libre/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Mercado Libre search.  |
| `sort` | string |  | Parameter is used for sorting results. Available options:price_asc: lowest price firstprice_desc: highest price first  |
| `start` | string |  | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 48 is the 2nd page of results, 96 is the 3rd page of results, etc.).…  |
| `filters` | string |  | Parameter defines the filters to apply, like a brand, a condition, or a price range. You can find their values in filters of the results: each option has a value. Separate several values with ,. For example,…  |
| `mercado_libre_domain` | string |  | Parameter defines the Mercado Libre domain to use. It defaults to mercadolivre.com.br. Available options: mercadolivre.com.br - Brazil (Brasil) (default) mercadolibre.com.ar - Argentina mercadolibre.com.mx - Mexico…  |

## Details

This endpoint returns product listings from Mercado Libre search pages, including prices, item conditions, seller names, and available facets. It requires a search query string and supports optional parameters for regional domains, filters, sorting orders, and pagination offsets.

### Use cases

- Compare catalog prices and discounts across different Latin American regional domains.
- Identify top-ranking merchants and authorized distributors for consumer electronics.
- Track product customer ratings and installment terms for competitive analysis.
- Extract category filter IDs and item condition counts for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mercado-libre/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "iphone"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Mercado Libre search. |
| `mercado_libre_domain` | string | No | Parameter defines the Mercado Libre domain to use. It defaults to mercadolivre.com.br. Available options: mercadolivre.com.br - Brazil (Brasil) (default) mercadolibre.com.ar - Argentina mercadolibre.com.mx - Mexico (México) mercadolibre.cl - Chile mercadolibre.com.co - Colombia mercadolibre.com.pe - Peru (Perú) mercadolibre.com.uy - Uruguay |
| `filters` | string | No | Parameter defines the filters to apply, like a brand, a condition, or a price range. You can find their values in filters of the results: each option has a value. Separate several values with ,. For example, BRAND:591,ITEM_CONDITION:2230284 shows only new (ITEM_CONDITION:2230284) Nespresso (BRAND:591) products. |
| `sort` | string | No | Parameter is used for sorting results. Available options:price_asc: lowest price firstprice_desc: highest price first |
| `start` | string | No | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 48 is the 2nd page of results, 96 is the 3rd page of results, etc.). Mercado Libre serves up to 42 pages, so the maximum value is 2015. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "id": "ITEM_CONDITION",
      "name": "Condição",
      "options": [
        {
          "count": 320,
          "link": "https://lista.mercadolivre.com.br/celulares-telefones/celulares-smartphones/iphone/novo/iphone_NoIndex_True",
          "name": "Novo",
          "serpapi_link": "https://serpapi.com/search.json?engine=mercado_libre&filters=category%3AMLB1055%2CITEM_CONDITION%3A2230284&mercado_libre_domain=mercadolivre.com.br&q=iphone",
          "value": "ITEM_CONDITION:2230284"
        }
      ]
    }
  ],
  "organic_results": [
    {
      "discount": "44% OFF",
      "installments": "ou R$ 3.399 em 10x R$ 339,91 sem juros",
      "link": "https://www.mercadolivre.com.br/iphone-16e-128-gb-preto-distribuidor-autorizado/p/MLB1046215784",
      "old_price": {
        "extracted": 5799.0,
        "raw": "R$ 5.799"
      },
      "position": 1,
      "price": {
        "currency": "R$",
        "extracted": 3229.0,
        "raw": "R$ 3.229"
      },
      "product_id": "MLB1046215784",
      "rating": 4.9,
      "seller": "Apple",
      "shipping": "Amanhã | Grátis",
      "thumbnail": "https://http2.mlstatic.com/D_Q_NP_2X_961264-MLA95713213402_102025-E.webp",
      "title": "iPhone 16e (128 GB) - Preto - Distribuidor Autorizado"
    }
  ],
  "pagination": {
    "current": 1,
    "next": "https://lista.mercadolivre.com.br/iphone_Desde_49_NoIndex_True"
  },
  "search_information": {
    "organic_results_state": "Results for exact spelling",
    "total_results": 4132
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:09 UTC",
    "id": "6b315a21bb4143cd41c05383",
    "json_endpoint": "https://serpapi.com/searches/kaqmiUrW1N5EDF5q3iQMcWYX67n2JyDjDatHwcuQYw4/6b315a21bb4143cd41c05383.json",
    "markdown_endpoint": "https://serpapi.com/searches/kaqmiUrW1N5EDF5q3iQMcWYX67n2JyDjDatHwcuQYw4/6b315a21bb4143cd41c05383.md",
    "mercado_libre_url": "https://lista.mercadolivre.com.br/iphone",
    "processed_at": "2026-12-27 18:34:09 UTC",
    "raw_html_file": "https://serpapi.com/searches/kaqmiUrW1N5EDF5q3iQMcWYX67n2JyDjDatHwcuQYw4/6b315a21bb4143cd41c05383.html",
    "status": "Success",
    "total_time_taken": 3.35
  },
  "search_parameters": {
    "engine": "mercado_libre",
    "mercado_libre_domain": "mercadolivre.com.br",
    "q": "iphone"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=mercado_libre&mercado_libre_domain=mercadolivre.com.br&q=iphone&start=48"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | The title or display name of the listed product. |
| `organic_results[].product_id` | The unique product identifier on Mercado Libre. |
| `organic_results[].price.extracted` | The current numeric listing price. |
| `organic_results[].old_price.extracted` | The original numeric listing price before discounts. |
| `organic_results[].seller` | The name of the merchant or brand selling the item. |
| `organic_results[].rating` | The average review rating for the product. |
| `filters[].options[].value` | The parameter value string applied to restrict search results. |
| `search_information.total_results` | The total number of matching listings found for the query. |

### Notes

- The `mercado_libre_domain` parameter defaults to `mercadolivre.com.br` and supports domains for Argentina, Mexico, Chile, Colombia, Peru, and Uruguay.
- Pagination advances via the `start` parameter in increments of 48, with a maximum value of 2015 across 42 pages.
- Filter strings accept comma-separated key-value pairs copied from the response `filters[].options[].value` field.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mercado-libre/search.json`](../../../catalog/models/mercado-libre/search.json) · Store page: https://www.sandbase.ai/model/mercado-libre/search
