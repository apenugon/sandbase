# Vulnerabilities CPE Product Search API: pricing, parameters and code examples

`vulnerabilities/product-search` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fproduct-search#inspect)

**Price:** $0.038395 per run in this example (actual price may vary) · **Modes:** sync

Search the NVD Common Platform Enumeration dictionary for software and hardware records matching a vendor or product name. Returns official CPE names, version numbers, and metadata.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.038395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.038395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fproduct-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fproduct-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/product-search", "keyword": "apache tomcat"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/product-search', {'keyword': 'apache tomcat'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/product-search", {
  "keyword": "apache tomcat"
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
	result, err := c.Run(ctx, "vulnerabilities/product-search", sandbase.Params{
		"keyword": "apache tomcat",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/product-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Vendor or product name such as openssl or apache tomcat, up to 100 characters. Add a version number to narrow it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves matching product entries from the NVD Common Platform Enumeration dictionary based on a vendor or product name. It requires a keyword string, with an optional version number to narrow down matches. Responses include standardized CPE identifiers, vendor labels, product titles, and version details.

### Use cases

- Map installed software packages to standardized CPE names for inventory tracking.
- Verify official vendor and product naming conventions prior to vulnerability checks.
- Find exact version strings associated with a specific application release.
- Inspect whether a particular CPE identifier is flagged as deprecated.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/product-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "apache tomcat"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Vendor or product name such as openssl or apache tomcat, up to 100 characters. Add a version number to narrow it. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_search",
  "count": 20,
  "next_page_token": "pt1.IDjELGs7PmSmUoXPzr6qIaV5PlpdLseCrWyJSiMolzwKPkWxvaHY7Nj7EZJe_4B7PazsQzVAatX3Wf7PQSa34gwiS8ZGActvToZ0mmVj7qg1bAm9q920e1fNQ65kzwL3zLPL3tg3DI7ZoKIsH5WBISLSK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vulnerabilities",
  "results": [
    {
      "attribution": "This product uses the NVD API but is not endorsed or certified by the NVD.",
      "collected_at": "2026-12-27T14:59:23+00:00",
      "cpe_name": "cpe:2.3:a:apache:tomcat:10.1.60:*:*:*:*:*:*:*",
      "cpe_name_id": "E0B89DDB-B3EE-4F0B-940F-CFFED804F50F",
      "created_at": "2026-11-10T19:41:46.050000+00:00",
      "is_deprecated": false,
      "license": "US-Public-Domain",
      "platform": "vulnerabilities",
      "product": "tomcat",
      "rank": 1,
      "source": "nvd",
      "title": "Apache Software Foundation Tomcat 10.1.60",
      "total_count": 1000,
      "updated_at": "2026-11-10T19:41:46.050000+00:00",
      "vendor": "apache",
      "version": "10.1.60"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].cpe_name` | Standardized Common Platform Enumeration 2.3 string representing the specific release. |
| `results[].cpe_name_id` | Unique UUID assigned to the CPE dictionary record. |
| `results[].title` | Full human-readable title of the vendor product and version. |
| `results[].vendor` | Vendor name component parsed from the CPE string. |
| `results[].product` | Product name component parsed from the CPE string. |
| `results[].version` | Version identifier parsed from the CPE string. |
| `results[].is_deprecated` | Boolean indicator showing if this CPE record is obsolete. |
| `next_page_token` | Token to supply as page_token in the next request to fetch subsequent entries. |
| `pagination.has_more` | Boolean status indicating whether additional pages exist. |

### Notes

- Supply a vendor or product keyword up to 100 characters, optionally adding a version number to narrow results.
- Results return up to 20 records per page, with a limit of 400 total records per search.
- To access subsequent pages, supply the next_page_token value into the page_token parameter.

### Pricing

$0.038395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/product-search.json`](../../../catalog/models/vulnerabilities/product-search.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/product-search
