# Amazon Promotion Details API: pricing, parameters and code examples

`amazon/promotion` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fpromotion#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get promotion terms, schedules, savings, and qualifying products from an Amazon promotion page using a promotion ID.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpromotion#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpromotion#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/promotion", "promotion_id": "A1C1U2DDI9B2GB"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/promotion', {'promotion_id': 'A1C1U2DDI9B2GB'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/promotion", {
  "promotion_id": "A1C1U2DDI9B2GB"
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
	result, err := c.Run(ctx, "amazon/promotion", sandbase.Params{
		"promotion_id": "A1C1U2DDI9B2GB",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/promotion` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `language` | string |  | Parameter defines the language to use for the Amazon search. It's a locale name represented as <language>_<REGION>. (e.g., on amazon.com en_US for English, es_US for Spanish, or on amazon.co.jp ja_JP for Japanese).…  |
| `promotion_id` | string | yes | Parameter defines the Amazon promotion ID of the promotion page you want to retrieve. It's the ID in the promotion's /promotion/psp/[PROMOTION ID] page URL and /promotion/details/popup/[PROMOTION ID] terms URL (e.g.,…  |
| `amazon_domain` | string |  | Parameter defines the Amazon domain to use. It defaults to amazon.com. Head to [Amazon domains](https://serpapi.com/amazon-domains) for a full list of supported Amazon domains. amazon.cn is not supported, as Amazon no…  |
| `include_products` | string |  | Set to true to retrieve items qualifying for the promotion (may result in a longer response time). Set to false (default) to only retrieve the promotion details.  |

## Details

This API retrieves structured details from Amazon promotion pages, including promotion titles, savings, terms, and eligibility rules. It requires an Amazon promotion ID and supports custom regional domains and localized languages. You can also configure requests to return all qualifying items associated with the promotion.

### Use cases

- Track active promotional discounts and savings schedules across brand campaigns.
- Verify promotion terms and redemption guidelines across regional Amazon domains.
- Inspect lists of qualifying items associated with specific promotional deals.
- Monitor deal status and detect expired or discontinued promotions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/promotion" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"promotion_id": "A1C1U2DDI9B2GB"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `promotion_id` | string | Yes | Parameter defines the Amazon promotion ID of the promotion page you want to retrieve. It's the ID in the promotion's /promotion/psp/[PROMOTION ID] page URL and /promotion/details/popup/[PROMOTION ID] terms URL (e.g., A1C1U2DDI9B2GB). |
| `amazon_domain` | string | No | Parameter defines the Amazon domain to use. It defaults to amazon.com. Head to [Amazon domains](https://serpapi.com/amazon-domains) for a full list of supported Amazon domains. amazon.cn is not supported, as Amazon no longer serves promotion pages there. |
| `language` | string | No | Parameter defines the language to use for the Amazon search. It's a locale name represented as <language>_<REGION>. (e.g., on amazon.com en_US for English, es_US for Spanish, or on amazon.co.jp ja_JP for Japanese). Which languages are available depends on amazon_domain. Head to Amazon languages for a full list of supported [Amazon languages](https://serpapi.com/amazon-languages). |
| `include_products` | string | No | Set to true to retrieve items qualifying for the promotion (may result in a longer response time). Set to false (default) to only retrieve the promotion details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "error": "Promotion has ended or was not found.",
  "search_metadata": {
    "amazon_promotion_url": "https://www.amazon.com/promotion/psp/A1C1U2DDI9B2GB?",
    "created_at": "2026-12-27 18:33:51 UTC",
    "id": "6b315a0f94c42b4fd89d1b30",
    "json_endpoint": "https://serpapi.com/searches/_SdDtm3uMMQkc5vzyCd_wLTwGD-enC4s3jV6b_j2Ouo/6b315a0f94c42b4fd89d1b30.json",
    "markdown_endpoint": "https://serpapi.com/searches/_SdDtm3uMMQkc5vzyCd_wLTwGD-enC4s3jV6b_j2Ouo/6b315a0f94c42b4fd89d1b30.md",
    "processed_at": "2026-12-27 18:33:51 UTC",
    "raw_html_file": "https://serpapi.com/searches/_SdDtm3uMMQkc5vzyCd_wLTwGD-enC4s3jV6b_j2Ouo/6b315a0f94c42b4fd89d1b30.html",
    "status": "Success",
    "total_time_taken": 0.78
  },
  "search_parameters": {
    "amazon_domain": "amazon.com",
    "device": "desktop",
    "engine": "amazon_promotion",
    "promotion_id": "A1C1U2DDI9B2GB"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `error` | Error message explaining why promotion details could not be retrieved. |
| `search_metadata.amazon_promotion_url` | Direct URL of the queried Amazon promotion page. |
| `search_metadata.created_at` | Timestamp marking when the query was processed in UTC. |
| `search_metadata.id` | Unique identifier assigned to the query request. |
| `search_metadata.status` | Processing status of the API request. |
| `search_metadata.total_time_taken` | Total duration of the request execution in seconds. |
| `search_parameters.amazon_domain` | Amazon regional domain targeted by the query. |
| `search_parameters.promotion_id` | Amazon promotion identifier provided in the request. |

### Notes

- The promotion_id corresponds to the identifier found in the Amazon promotion URL path after /promotion/psp/.
- Setting include_products to true retrieves eligible items but may extend the overall response time.
- Requests directed to amazon.cn are unsupported as Amazon no longer operates promotion pages on that domain.
- When a promotion has expired or does not exist, the response returns an error field indicating its status.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/promotion.json`](../../../catalog/models/amazon/promotion.json) · Store page: https://www.sandbase.ai/model/amazon/promotion
