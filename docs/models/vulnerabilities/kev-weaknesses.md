# Vulnerabilities Exploited Weaknesses API: pricing, parameters and code examples

`vulnerabilities/kev-weaknesses` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fkev-weaknesses#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List Common Weakness Enumeration (CWE) categories ranked by the number of known exploited vulnerabilities linked to them. Filter by keyword and sort by vulnerability count, ransomware association, or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fkev-weaknesses#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fkev-weaknesses#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/kev-weaknesses"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/kev-weaknesses', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/kev-weaknesses", {});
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
	result, err := c.Run(ctx, "vulnerabilities/kev-weaknesses", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/kev-weaknesses` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the results: kev_count (default), ransomware_count or cwe_id.  |
| `order` | string |  | desc for highest or newest first (default) or asc for the reverse.  |
| `keyword` | string |  | Only weakness types whose ID contains this text, such as CWE-78. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns counts of known exploited CVEs grouped by weakness type. It accepts optional filters for specific CWE identifier substrings alongside sorting and ordering controls. Responses include up to 20 weakness entries per page.

### Use cases

- Prioritize secure code reviews based on the software weakness types adversaries exploit most often.
- Track weakness categories most frequently linked to ransomware campaigns.
- Audit security remediation roadmaps against dominant historical CWE patterns.
- Inspect representative CVE IDs for specific weakness classes under active exploitation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/kev-weaknesses" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Only weakness types whose ID contains this text, such as CWE-78. Optional. |
| `order` | string | No | desc for highest or newest first (default) or asc for the reverse. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order of the results: kev_count (default), ransomware_count or cwe_id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "kev_weaknesses",
  "count": 20,
  "next_page_token": "pt1.8Od6bBa4QSFcYSkR2pNnuqJuLSbCmFAlSGFn29WxnUAnNeFNpWUoISgLLzngLUokirwcAaS7T5tZmhhQ_8S0IjMGixNsk5MItfMFSpqxTd1hONiK2xU3MJ8Q5JWGOazEGPYQ-idFeJhX2SZr73rhI1cso...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "CISA Known Exploited Vulnerabilities Catalog via cisagov/kev-data (CC0 1.0 Public Domain).",
      "collected_at": "2026-12-27T14:59:23+00:00",
      "cwe_id": "CWE-78",
      "kev_count": 123,
      "latest_added_date": "2026-12-23",
      "license": "CC0-1.0",
      "platform": "vulnerabilities",
      "rank": 1,
      "ransomware_count": 12,
      "sample_cve_ids": [
        "CVE-2026-125615"
      ],
      "source": "cisa_kev",
      "total_count": 208
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of weakness records returned in the current response page. |
| `next_page_token` | Token to pass as page_token in the subsequent call to retrieve the next page. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of records are available. |
| `results[].cwe_id` | Standard Common Weakness Enumeration identifier, such as CWE-78. |
| `results[].kev_count` | Total count of known exploited vulnerabilities cataloged under this weakness. |
| `results[].ransomware_count` | Total number of vulnerabilities under this weakness linked to known ransomware campaigns. |
| `results[].latest_added_date` | Calendar date when the most recent vulnerability for this weakness entered the catalog. |
| `results[].sample_cve_ids[]` | List of representative Common Vulnerabilities and Exposures identifiers exhibiting this weakness. |
| `results[].rank` | Rank position of the weakness type within the sorted result set. |

### Notes

- Leave page_token empty on the initial request, then pass next_page_token back to fetch successive pages of 20 items.
- Sorting supports kev_count, ransomware_count, or cwe_id in descending (desc) or ascending (asc) order.
- The keyword parameter matches substrings within weakness identifiers, such as CWE-78.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/kev-weaknesses.json`](../../../catalog/models/vulnerabilities/kev-weaknesses.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/kev-weaknesses
