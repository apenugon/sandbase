# Government Contracts EU Award Notice Search API: pricing, parameters and code examples

`gov-contracts/eu-awards` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Feu-awards#inspect)

**Price:** $0.019188 per run in this example (actual price may vary) · **Modes:** sync

Search EU and EEA public contract award notices by country, CPV classification, date range, or keyword. Returns winning vendors, buyer names, and award amounts sorted newest first.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Feu-awards#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Feu-awards#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/eu-awards"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/eu-awards', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/eu-awards", {});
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
	result, err := c.Run(ctx, "gov-contracts/eu-awards", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/eu-awards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Two-letter country code of the buyer, such as DE, FR or PL. Optional.  |
| `keyword` | string |  | Words as they appear in the notice, in its own language, such as software or Reinigung; they are not translated. A buyer or winner name works too. Up to 100 characters. Optional.  |
| `cpv_code` | string |  | CPV code of what is bought: all 8 digits, such as 72212000 for application software programming, or the first 2 to 7, such as 7221. Finer codes below it are included. Take codes from cpv_codes on any row.  |
| `end_date` | string |  | Last publication day, YYYY-MM-DD. Leave it out to reach the newest notices; sent alone, it covers the 31 days up to it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First publication day, YYYY-MM-DD, from 2026-01-02 on and at most 30 days before end_date. Without end_date it must be within the last 30 days.  |
| `cpv_division` | string |  | Two-digit CPV division, such as 72 IT services, 45 construction, 33 medical equipment, 79 business services or 90 cleaning and environment. For finer codes use cpv_code; pass only one of the two.  |

## Details

This endpoint returns standard public procurement award notices across the EU and EEA, showing winning suppliers, buyers, and contract valuations. Requests accept optional filters for buyer country, CPV codes or divisions, text keywords, and a date range spanning up to 31 days. Results come ordered from newest to oldest with 20 entries per page.

### Use cases

- Track which companies win public IT service contracts across specific European countries.
- Monitor contract values awarded by municipal authorities in a target region.
- Analyze market share of competitors bidding on environmental and cleaning tenders.
- Alert procurement teams to recent awards matching specific CPV codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/eu-awards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Two-letter country code of the buyer, such as DE, FR or PL. Optional. |
| `cpv_code` | string | No | CPV code of what is bought: all 8 digits, such as 72212000 for application software programming, or the first 2 to 7, such as 7221. Finer codes below it are included. Take codes from cpv_codes on any row. |
| `cpv_division` | string | No | Two-digit CPV division, such as 72 IT services, 45 construction, 33 medical equipment, 79 business services or 90 cleaning and environment. For finer codes use cpv_code; pass only one of the two. |
| `end_date` | string | No | Last publication day, YYYY-MM-DD. Leave it out to reach the newest notices; sent alone, it covers the 31 days up to it. |
| `keyword` | string | No | Words as they appear in the notice, in its own language, such as software or Reinigung; they are not translated. A buyer or winner name works too. Up to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First publication day, YYYY-MM-DD, from 2026-01-02 on and at most 30 days before end_date. Without end_date it must be within the last 30 days. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_awards",
  "count": 20,
  "next_page_token": "pt1.EYlcRZvxrK0CNypeCY4lR6FvCTGrJ9AyLmxH8I81fLqasZ-0vjbYqEbDVtWZMqbVz7nax0MyJR7xpnnUyUn_WoBYI0ocSlKuBxLUBoZmYVVAXMzqBEC9diykpSxrcq3D17ENvGQot8Z_idYgRvi9tOigK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Tenders Electronic Daily (TED), Publications Office of the European Union (https://ted.europa.eu), CC BY 4.0 / CC0 metadata.",
      "buyer_countries": [
        "FI"
      ],
      "buyer_name": "Turun kaupunki",
      "collected_at": "2026-12-27T14:52:10+00:00",
      "cpv_codes": [
        "72000000"
      ],
      "currency": "EUR",
      "license": "CC-BY-4.0 / CC0-1.0",
      "notice_type": "can-standard",
      "pdf_url": "https://ted.europa.eu/en/notice/903322-2026/pdf",
      "platform": "gov_contracts",
      "publication_number": "903322-2026",
      "published_at": "2026-12-24",
      "rank": 1,
      "source": "eu_ted",
      "stage": "award",
      "title": "Pysäköintilupajärjestelmä",
      "total_count": 33635,
      "url": "https://ted.europa.eu/en/notice/-/detail/903322-2026",
      "value_amount": 245000,
      "winner_countries": [
        "FI"
      ],
      "winner_name": "IGL-Technologies Oy",
      "xml_url": "https://ted.europa.eu/en/notice/903322-2026/xml"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].buyer_name` | Name of the government organization or contracting authority awarding the contract. |
| `results[].winner_name` | Name of the contractor or consortium awarded the tender. |
| `results[].value_amount` | Total financial figure awarded for the contract in the indicated currency. |
| `results[].currency` | Three-letter currency code for the contract valuation amount. |
| `results[].cpv_codes[]` | Common Procurement Vocabulary classification codes identifying the goods or services. |
| `results[].buyer_countries[]` | Two-letter country codes representing the location of the contracting authority. |
| `results[].pdf_url` | Direct link to download the official notice as a PDF document. |
| `next_page_token` | Cursor string to provide in page_token on subsequent queries to retrieve the next page. |

### Notes

- A single query covers at most 31 days between start_date and end_date.
- Provide either cpv_code or cpv_division, but do not pass both in the same request.
- Pagination uses next_page_token, which must be passed into page_token on the next call alongside unchanged parameters.
- Keywords match text in the original language of the document without translation.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/eu-awards.json`](../../../catalog/models/gov-contracts/eu-awards.json) · Store page: https://www.sandbase.ai/model/gov-contracts/eu-awards
