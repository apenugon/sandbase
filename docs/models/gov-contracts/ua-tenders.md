# Government Contracts Ukraine Tender Search API: pricing, parameters and code examples

`gov-contracts/ua-tenders` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-tenders#inspect)

**Price:** $0.028791 per run in this example (actual price may vary) · **Modes:** sync

Search Ukrainian public tenders on Prozorro by keyword, buyer name, or notice ID. Returns procurement details including buyer organization, status, currency, and total amount.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.028791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.028791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/ua-tenders", "keyword": "ноутбук"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/ua-tenders', {'keyword': 'ноутбук'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/ua-tenders", {
  "keyword": "ноутбук"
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
	result, err := c.Run(ctx, "gov-contracts/ua-tenders", sandbase.Params{
		"keyword": "ноутбук",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/ua-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words in Ukrainian, such as ноутбук; a buyer name or a notice number starting with UA- works too. Up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint queries Ukrainian public procurement notices listed on the Prozorro platform. It requires a keyword string in Ukrainian, a buyer name, or a tender identifier prefixed with UA-. Results return in batches of 20 items, providing procurement value, location, and award status.

### Use cases

- Track public sector bidding opportunities matching specific product keywords.
- Monitor procurement activity and expenditure for specific Ukrainian government bodies.
- Inspect the final award status and contract value for an identified tender reference number.
- Aggregate public procurement market volume across municipal and regional buyers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/ua-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ноутбук"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words in Ukrainian, such as ноутбук; a buyer name or a notice number starting with UA- works too. Up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ua_tenders",
  "count": 20,
  "next_page_token": "pt1.KxVMnSOJXtADzoVwCmtoyfnkfnrJW_juPlRtjGTg-THq4Vfb51U-BqMmUQnoSqo9-PTXsrSOjGatF90JVVQndi3RoAWzAdTV1p80VkJPqOLf_KPPGWouVaUmEwwCxby5Yuex03jfeQmhKiF3uCVuPLC5J...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Ukraine Prozorro Public Procurement API (https://public-api.prozorro.gov.ua, https://prozorro.gov.ua), licensed under CC BY 4.0.",
      "buyer_city": "м. Рівне",
      "buyer_name": "УПРАВЛІННЯ СЛУЖБИ БЕЗПЕКИ УКРАЇНИ В РІВНЕНСЬКІЙ ОБЛАСТІ",
      "collected_at": "2026-12-27T14:52:17+00:00",
      "currency": "UAH",
      "is_vat_included": false,
      "license": "CC-BY-4.0",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "ua_prozorro",
      "status": "complete",
      "tender_id": "UA-2026-12-16-022600-a",
      "title": "Ноутбуки; Ноутбуки",
      "total_count": 1000,
      "url": "https://prozorro.gov.ua/tender/UA-2026-12-16-022600-a",
      "value_amount": 1871110.83
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].tender_id` | Official identifier assigned to the public procurement notice. |
| `results[].title` | Name or subject matter of the tender in Ukrainian. |
| `results[].status` | Current state of the tender, such as complete or unsuccessful. |
| `results[].buyer_name` | Official title of the procuring entity or government department. |
| `results[].buyer_city` | Municipality or locality where the procuring entity operates. |
| `results[].value_amount` | Estimated or awarded monetary value of the procurement contract. |
| `results[].currency` | Three-letter currency code used for the tender value, typically UAH. |
| `results[].is_vat_included` | Boolean flag showing whether value_amount includes value-added tax. |
| `next_page_token` | Opaque string passed to the page_token input parameter to retrieve the next page of results. |

### Notes

- Search queries accept Ukrainian text, buyer names, or tender identifiers up to 100 characters in length.
- Each response contains up to 20 results, with a maximum cap of 1,000 matches per search query.
- Omit page_token on the initial call, then provide the returned next_page_token to navigate further pages.
- Data is licensed under CC BY 4.0 and requires retaining the attribution notice.

### Pricing

$0.028791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/ua-tenders.json`](../../../catalog/models/gov-contracts/ua-tenders.json) · Store page: https://www.sandbase.ai/model/gov-contracts/ua-tenders
