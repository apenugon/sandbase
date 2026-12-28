# Vulnerabilities Exploited CVEs by Vendor API: pricing, parameters and code examples

`vulnerabilities/kev-vendors` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fkev-vendors#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List known exploited vulnerability counts grouped by vendor, with options to filter by vendor name and sort by risk metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fkev-vendors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fkev-vendors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/kev-vendors"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/kev-vendors', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/kev-vendors", {});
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
	result, err := c.Run(ctx, "vulnerabilities/kev-vendors", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/kev-vendors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the results: kev_count (default), ransomware_count, latest_added date or vendor name.  |
| `order` | string |  | desc for highest or newest first (default) or asc for the reverse.  |
| `keyword` | string |  | Only vendors whose name contains this text, such as micro. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns aggregated counts of known exploited vulnerabilities across software and hardware vendors. It provides total cataloged flaws, ransomware associations, and top affected products for each vendor. Optional parameters allow filtering by vendor name keyword and sorting by total counts, ransomware links, or addition dates.

### Use cases

- Track which technology vendors carry the highest volume of actively exploited flaws.
- Identify vendors whose products are most frequently targeted in ransomware attacks.
- Retrieve top affected product lines for a specific vendor using a name keyword.
- Monitor how recently a given vendor had new exploited vulnerabilities added to the catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/kev-vendors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Only vendors whose name contains this text, such as micro. Optional. |
| `order` | string | No | desc for highest or newest first (default) or asc for the reverse. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order of the results: kev_count (default), ransomware_count, latest_added date or vendor name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "kev_vendors",
  "count": 20,
  "next_page_token": "pt1.3lVyE63es1LXpgwHZrEVILqWeYjNBfq1cIBh6k8JeRcIDI6l_ytzMS8zwKlZJL80OB-soWlZI00FiSCubNDzaOGUuUmw7bsoKZb04LTxwme80D69Ph1pfj_M1X3wtDoxCN_ykzX5Vl4KQkklZ3ruLHZeD...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "CISA Known Exploited Vulnerabilities Catalog via cisagov/kev-data (CC0 1.0 Public Domain).",
      "collected_at": "2026-12-27T14:59:21+00:00",
      "first_added_date": "2021-11-03",
      "kev_count": 396,
      "latest_added_date": "2026-12-16",
      "license": "CC0-1.0",
      "platform": "vulnerabilities",
      "rank": 1,
      "ransomware_count": 118,
      "source": "cisa_kev",
      "top_products": [
        "Windows"
      ],
      "total_count": 312,
      "vendor": "Microsoft"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of vendor records returned in the current response page. |
| `next_page_token` | Cursor token to supply as page_token to retrieve the next page of results. |
| `results[].vendor` | Name of the software or hardware vendor. |
| `results[].rank` | Sequential rank of the vendor based on the chosen sort order. |
| `results[].kev_count` | Total count of cataloged known exploited vulnerabilities attributed to this vendor. |
| `results[].ransomware_count` | Number of the vendor's vulnerabilities associated with known ransomware campaigns. |
| `results[].top_products[]` | Names of the vendor's products with the highest number of cataloged vulnerabilities. |
| `results[].first_added_date` | Date when the vendor's first vulnerability was logged in the catalog. |
| `results[].latest_added_date` | Date when the vendor's most recent vulnerability was logged in the catalog. |

### Notes

- Each page returns up to 20 vendor entries.
- Provide next_page_token as the page_token parameter with identical query filters to view subsequent pages.
- Results sort by kev_count in descending order when sort and order are omitted.
- The final page of results does not contain a next_page_token value.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/kev-vendors.json`](../../../catalog/models/vulnerabilities/kev-vendors.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/kev-vendors
