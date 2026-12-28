# Amazon Pharmacy Medication Search API: pricing, parameters and code examples

`amazon/pharmacy-search` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fpharmacy-search#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Amazon Pharmacy for medications using keywords, category filters, and delivery zip codes. Retrieve product listings with drug strengths, forms, retail prices, and estimated copays.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpharmacy-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpharmacy-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/pharmacy-search", "k": "Levothyroxine"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/pharmacy-search', {'k': 'Levothyroxine'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/pharmacy-search", {
  "k": "Levothyroxine"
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
	result, err := c.Run(ctx, "amazon/pharmacy-search", sandbase.Params{
		"k": "Levothyroxine",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/pharmacy-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `k` | string | yes | Parameter defines the medication you want to search. For example, Levothyroxine or cream.  |
| `s` | string |  | Parameter is used for sorting results. Available options: relevancerank - Featured (default) price-asc-rank - Price: Low to High price-desc-rank - Price: High to Low review-rank - Avg. Customer Review date-desc-rank -…  |
| `dc` | string |  | Parameter defines the exclusion of results from an auto-corrected query when the original query is spelled wrong. It can be set to true to exclude these results, or false to include them (default).  |
| `rh` | string |  | Parameter defines how to filter results based on their attributes. The structure is a list of key:value pairs separated by ,. For example, p_n_feature_fourteen_browse-bin:19763604011 filters for **Generic**…  |
| `page` | string |  | Parameter defines the page number. It defaults to 1 and must be an integer greater than or equal to 1. Follow serpapi_pagination.next for the next page of results.  |
| `language` | string |  | Parameter defines the language to use for the search. It can be set to en_US (English, default) or es_US (Spanish – Translated).  |
| `delivery_zip` | string |  | Parameter defines the five-digit US ZIP code to deliver to (e.g., 02108). Pass it as a string to preserve leading zeroes. Without it, results are for a delivery location in the US. The delivery information is for the…  |

## Details

This API returns medication listings from Amazon Pharmacy based on keyword queries, sorting options, and location filters. Each result provides item details such as dosage form, strength, supply duration, and estimated insurance costs. Input requires a search term, with optional parameters to control pagination, language, and delivery destination.

### Use cases

- Compare retail pricing and insurance estimates between generic and brand-name medications.
- Verify available strengths, forms, and supply intervals for specific prescription drugs.
- Identify which pharmacy items require a prescription or qualify for FSA and HSA reimbursement.
- Check product availability and delivery options for specific US postal codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/pharmacy-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"k": "Levothyroxine"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `k` | string | Yes | Parameter defines the medication you want to search. For example, Levothyroxine or cream. |
| `language` | string | No | Parameter defines the language to use for the search. It can be set to en_US (English, default) or es_US (Spanish – Translated). |
| `delivery_zip` | string | No | Parameter defines the five-digit US ZIP code to deliver to (e.g., 02108). Pass it as a string to preserve leading zeroes. Without it, results are for a delivery location in the US. The delivery information is for the ZIP code. For some locations, like Alaska, Hawaii, and Puerto Rico, Amazon Pharmacy doesn't show details, prices, or delivery information. |
| `s` | string | No | Parameter is used for sorting results. Available options: relevancerank - Featured (default) price-asc-rank - Price: Low to High price-desc-rank - Price: High to Low review-rank - Avg. Customer Review date-desc-rank - Newest Arrivals exact-aware-popularity-rank - Best Sellers **Amazon Pharmacy returns a different set of results when they're sorted, often a smaller one, and its price order is approximate.** |
| `rh` | string | No | Parameter defines how to filter results based on their attributes. The structure is a list of key:value pairs separated by ,. For example, p_n_feature_fourteen_browse-bin:19763604011 filters for **Generic** medications. Head to [Amazon Pharmacy Filters](https://serpapi.com/amazon-pharmacy-filters#common-filter-values) for common filter values. Available filters depend on the query, language, and device and are returned in filters. Follow a filter's serpapi_link to apply it. Department filters (n or n:...) are not supported, because searches are scoped to Amazon Pharmacy. |
| `dc` | string | No | Parameter defines the exclusion of results from an auto-corrected query when the original query is spelled wrong. It can be set to true to exclude these results, or false to include them (default). |
| `page` | string | No | Parameter defines the page number. It defaults to 1 and must be an integer greater than or equal to 1. Follow serpapi_pagination.next for the next page of results. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": {
    "brand_preference": [
      {
        "link": "https://www.amazon.com/s?k=Levothyroxine&i=amazon-pharmacy&rh=n%3A19763358011%2Cp_n_feature_fourteen_browse-bin%3A19763603011&dc&language=en_US&qid=179839642...",
        "name": "Brand",
        "position": 1,
        "rh": "p_n_feature_fourteen_browse-bin:19763603011",
        "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=amazon_pharmacy&k=Levothyroxine&language=en_US&rh=p_n_feature_fourteen_browse-bin%3A19763603011"
      }
    ],
    "deals_discounts": [
      {
        "link": "https://www.amazon.com/s?k=Levothyroxine&i=amazon-pharmacy&rh=n%3A19763358011%2Cp_n_deal_type%3A23566065011&dc&language=en_US&qid=1798396426&rnid=23566063011...",
        "name": "All Discounts",
        "position": 1,
        "rh": "p_n_deal_type:23566065011",
        "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=amazon_pharmacy&k=Levothyroxine&language=en_US&rh=p_n_deal_type%3A23566065011"
      }
    ],
    "fsa_or_hsa_eligible": [
      {
        "link": "https://www.amazon.com/s?k=Levothyroxine&i=amazon-pharmacy&rh=n%3A19763358011%2Cp_n_hba_program%3A17904039011&dc&language=en_US&qid=1798396426&rnid=179040380...",
        "name": "FSA or HSA Eligible",
        "position": 1,
        "rh": "p_n_hba_program:17904039011",
        "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=amazon_pharmacy&k=Levothyroxine&language=en_US&rh=p_n_hba_program%3A17904039011"
      }
    ]
  },
  "organic_results": [
    {
      "asin": "B08429CF3B",
      "badges": [
        "Prescription Required"
      ],
      "currency": "USD",
      "delivery": [
        "FREE delivery"
      ],
      "details": [
        "Tablet"
      ],
      "extracted_insurance_estimate": 2.0,
      "extracted_prime_price": 3.98,
      "extracted_retail_price": 13.5,
      "form": "Tablet",
      "insurance_estimate": "$2.00",
      "link": "https://pharmacy.amazon.com/LEVOTHYROXINE-50-MCG-TAB/dp/B08429CF3B?ref_=sr_1_1&s=amazon-pharmacy&keywords=Levothyroxine&dib_tag=se&dib=eyJ2IjoiMSJ9.kR5e_3Cwm...",
      "link_clean": "https://pharmacy.amazon.com/LEVOTHYROXINE-50-MCG-TAB/dp/B08429CF3B/",
      "position": 1,
      "prime_price": "$3.98",
      "retail_price": "$13.50",
      "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=amazon_pharmacy_product&language=en_US&asin=B08429CF3B",
      "strength": "50mcg",
      "supply": "30 days supply",
      "thumbnail": "https://m.media-amazon.com/images/I/21jAbapttrL._UY218_.jpg",
      "title": "Levothyroxine (Generic for Levoxyl, Synthroid, Unithroid)"
    }
  ],
  "search_information": {
    "page": 1,
    "query_displayed": "Levothyroxine",
    "store": "amazon-pharmacy",
    "total_results": 24
  },
  "search_metadata": {
    "amazon_pharmacy_url": "https://www.amazon.com/s?k=Levothyroxine&i=amazon-pharmacy&language=en_US",
    "created_at": "2026-12-27 18:33:45 UTC",
    "id": "6b315a09bb4143ced270ab8a",
    "json_endpoint": "https://serpapi.com/searches/A0sfT1WX0o5r6Pc92FZ6qGjrMBAZELjrFtc2XjuLT6E/6b315a09bb4143ced270ab8a.json",
    "markdown_endpoint": "https://serpapi.com/searches/A0sfT1WX0o5r6Pc92FZ6qGjrMBAZELjrFtc2XjuLT6E/6b315a09bb4143ced270ab8a.md",
    "processed_at": "2026-12-27 18:33:45 UTC",
    "raw_html_file": "https://serpapi.com/searches/A0sfT1WX0o5r6Pc92FZ6qGjrMBAZELjrFtc2XjuLT6E/6b315a09bb4143ced270ab8a.html",
    "status": "Success",
    "total_time_taken": 1.98
  },
  "search_parameters": {
    "device": "desktop",
    "engine": "amazon_pharmacy",
    "k": "Levothyroxine",
    "language": "en_US"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?device=desktop&engine=amazon_pharmacy&k=Levothyroxine&language=en_US&page=2"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].asin` | Unique Amazon Standard Identification Number assigned to the medication product. |
| `organic_results[].title` | Full title of the medication, including generic or brand equivalence. |
| `organic_results[].form` | Physical dosage form of the medication, such as tablet or capsule. |
| `organic_results[].strength` | Dosage potency of the active ingredient per unit. |
| `organic_results[].supply` | Standard duration covered by the dispensed package, such as a 30-day supply. |
| `organic_results[].retail_price` | Listed cash retail price before insurance or membership discounts. |
| `organic_results[].insurance_estimate` | Estimated copay cost when applying standard insurance coverage. |
| `organic_results[].badges[]` | Regulatory and fulfillment labels attached to the medication, such as prescription requirements. |
| `search_information.total_results` | Total count of matching products found for the search query. |

### Notes

- Pass the delivery_zip parameter as a string to maintain leading zeroes for US postal codes.
- Applying sort parameters returns an altered, typically smaller set of results compared to the default relevance order.
- Department filters are unsupported because searches are fixed exclusively to the Amazon Pharmacy department.
- Pagination begins at page 1 and navigates sequentially using the page parameter.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/pharmacy-search.json`](../../../catalog/models/amazon/pharmacy-search.json) · Store page: https://www.sandbase.ai/model/amazon/pharmacy-search
