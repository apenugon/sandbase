# FDA Records Warning Letters API: pricing, parameters and code examples

`fda/records-warning-letters` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fda.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fda%2Frecords-warning-letters#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-warning-letters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-warning-letters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-warning-letters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-warning-letters', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fda/records-warning-letters", {});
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
	result, err := c.Run(ctx, "fda/records-warning-letters", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fda/records-warning-letters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `sort` | string |  | Sort.  |
| `year` | number |  | Letter issue year.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Full-text search over company, subject and letter text, e.g. semaglutide or "SCA Pharmaceuticals" in double quotes for a phrase.  |
| `issuing_office` | string |  | Issuing office words, e.g. Center for Drug Evaluation and Research or CDER.  |
| `issued_within_days` | number |  | Letters issued in the last 7, 30, 60 or 90 days.  |
| `posted_within_days` | number |  | Letters posted on fda.gov in the last 7, 30, 60 or 90 days.  |

## Details

This API searches FDA warning letters published on fda.gov since January 2021, providing company details, subjects, issuing offices, dates, and related response links. It accepts optional filters including full-text keywords, issuing office name, issue year, and publication recency windows.

### Use cases

- Monitor recently issued FDA warning letters within the last 7 to 90 days for regulatory tracking.
- Check a specific company or manufacturer's regulatory compliance history across FDA centers.
- Investigate enforcement actions concerning specific active ingredients, drugs, or dietary supplements.
- Track enforcement trends and common violation topics from a specific office such as CDER.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-warning-letters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `issued_within_days` | number | No | Letters issued in the last 7, 30, 60 or 90 days. |
| `issuing_office` | string | No | Issuing office words, e.g. Center for Drug Evaluation and Research or CDER. |
| `limit` | number | No | Limit. |
| `posted_within_days` | number | No | Letters posted on fda.gov in the last 7, 30, 60 or 90 days. |
| `query` | string | No | Full-text search over company, subject and letter text, e.g. semaglutide or "SCA Pharmaceuticals" in double quotes for a phrase. |
| `skip` | number | No | Skip. |
| `sort` | string | No | Sort. |
| `year` | number | No | Letter issue year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "letters": [
    {
      "closeout_letter": null,
      "company_name": "AgelessRX",
      "excerpt": null,
      "issuing_office": "Center for Drug Evaluation and Research (CDER)",
      "letter_id": "agelessrx-736478-11242026",
      "letter_issue_date": "2026-11-24",
      "posted_date": "2026-12-08",
      "response_letter": null,
      "subject": "False & Misleading Claims/Misbranded (Telehealth)",
      "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/agelessrx-736478-11242026"
    }
  ],
  "next_skip": 25,
  "observed_at_ms": 1797196924308,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://www.fda.gov/datatables/views/ajax?_drupal_ajax=1&_wrapper_format=drupal_ajax&pager_element=0&view_args=&view_base_path=inspections-compliance-enforce...",
  "total_matching": 3874
}
```

### Response fields

| Field | Meaning |
|---|---|
| `letters[].company_name` | The name of the company, organization, or individual that received the warning letter. |
| `letters[].letter_id` | The unique identifier string assigned to the warning letter, usable in detail lookups. |
| `letters[].issuing_office` | The FDA center or division that issued the warning letter, such as Center for Drug Evaluation and Research (CDER). |
| `letters[].letter_issue_date` | The date the warning letter was formally issued, formatted as YYYY-MM-DD. |
| `letters[].posted_date` | The date the letter was published to the FDA website, formatted as YYYY-MM-DD. |
| `letters[].subject` | The primary violation category or descriptive subject line of the warning letter. |
| `letters[].url` | The complete direct web URL to the warning letter on fda.gov. |
| `letters[].closeout_letter` | Link or metadata for an FDA close-out letter if the violations have been addressed, otherwise null. |
| `next_skip` | The offset value to pass into the skip parameter to retrieve the next page of results. |
| `total_matching` | The total number of warning letters that match the applied search filters. |

### Notes

- Only letters published since January 2021 are indexed; older archived letters are not available through this search.
- Recency filters `issued_within_days` and `posted_within_days` only accept intervals of 7, 30, 60, or 90 days.
- Paginate through results by supplying the returned `next_skip` value to the `skip` parameter in subsequent requests.
- To retrieve the complete text of an individual letter, pass the `letter_id` to [fda/records-warning-letter](/apis/fda/records-warning-letter).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-warning-letters.json`](../../../catalog/models/fda/records-warning-letters.json) · Store page: https://www.sandbase.ai/model/fda/records-warning-letters
