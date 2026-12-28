# Alibaba.com Buying Request Detail API: pricing, parameters and code examples

`alibaba-com/buying-request-detail` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fbuying-request-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Retrieve full details for an Alibaba.com request for quotation (RFQ) using its RFQ page link or token.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fbuying-request-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fbuying-request-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/buying-request-detail", "url": "https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/buying-request-detail', {'url': 'https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/buying-request-detail", {
  "url": "https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn"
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
	result, err := c.Run(ctx, "alibaba-com/buying-request-detail", sandbase.Params{
		"url": "https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/buying-request-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |

## Details

This endpoint extracts comprehensive information for an individual Alibaba.com buying request. It returns the title, item description, requested volume, buyer location, trade terms, and posting metadata. Supply the target RFQ URL or the string token from the link parameter to run the query.

### Use cases

- Evaluate RFQ terms such as required quantities and delivery deadlines for quoting opportunities.
- Inspect buyer location and trade requirements like DDP terms for logistics planning.
- Monitor active time remaining and buyer verification status on sourcing leads.
- Categorize inbound sourcing demand by taxonomy label and product descriptions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/buying-request-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "buying_request_detail",
  "platform": "alibaba_intl",
  "results": {
    "attachment_count": 2,
    "buyer_country_code": "US",
    "buyer_country_name": "United States",
    "category_id": "201761801",
    "category_name": "Animals & Dinosaurs",
    "collected_at": "2026-12-27T09:02:23+00:00",
    "description": "Hello,I’m interested in this product for an upcoming purchase.\nwhat is MOQ and lead time\nproduct: Plastic Key Chains\nKeywords: Stress Relief Toy Keychain\ncol...",
    "destination_country_name": "United States",
    "expected_delivery_at": "2027-01-11T00:00:00+00:00",
    "has_attachments": true,
    "id": "1685267199",
    "image_url": "https://sc04.alicdn.com/kf/A40b9df6f1fdd4261b1eec8093b03a232p.png",
    "is_buyer_email_verified": true,
    "platform": "alibaba_intl",
    "posted_at": "2026-12-12T00:00:00+00:00",
    "quantity": 1000,
    "quote_left_count": 0,
    "star_level": 3,
    "time_left_label": "12H 23M",
    "title": "Mechanical Keyboard Fidget Clicker Custom Acrylic LED Light Keychain Fidget Toy for Stress",
    "trade_term": "DDP",
    "unit": "Piece/Pieces",
    "url": "https://sourcing.alibaba.com/rfq_detail.htm?p=ID1jCMwu4X83EJRw9Jo6-fiXVXC2X0mw_8Izdcf56QLnNmOAobV5xlnb51I3W2H8sYx"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the endpoint. |
| `platform` | The identifier of the platform where the request was posted. |
| `results.id` | The unique numerical identifier of the buying request. |
| `results.title` | The headline title of the buying request. |
| `results.description` | The full text requirements and specifications provided by the buyer. |
| `results.quantity` | The number of units requested by the buyer. |
| `results.unit` | The measurement unit for the requested item quantity. |
| `results.buyer_country_name` | The name of the country where the buyer is based. |
| `results.trade_term` | The international commercial shipping term specified for the request. |
| `results.is_buyer_email_verified` | Indicates whether the buyer has verified their email address on the platform. |

### Notes

- Pass either the full RFQ page URL (including the 'p=' query parameter) or only the token string found after 'p='.
- Numeric row IDs are not accepted by the url parameter and will be rejected.
- Buyer direct contact information is not included in the response.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/buying-request-detail.json`](../../../catalog/models/alibaba-com/buying-request-detail.json) · Store page: https://www.sandbase.ai/model/alibaba-com/buying-request-detail
