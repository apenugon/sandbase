# Academic Data DOI Registrars API: pricing, parameters and code examples

`academic-data/publishers` · data API · Academic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/academic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=academic-data%2Fpublishers#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Search scholarly organizations and presses that register DOIs by name. Returns organization names, locations, assigned DOI prefixes, and DOI registration counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fpublishers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fpublishers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/publishers", "keyword": "springer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('academic-data/publishers', {'keyword': 'springer'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("academic-data/publishers", {
  "keyword": "springer"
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
	result, err := c.Run(ctx, "academic-data/publishers", sandbase.Params{
		"keyword": "springer",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/academic-data/publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Publisher name, such as Springer.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Search for academic organizations that register DOIs using a name query string. The response returns organization profiles, headquarters locations, assigned DOI prefixes, total DOI counts, and open reference ratios. Use pagination tokens to step through large result lists.

### Use cases

- Identify the DOI prefix assignments associated with a specific academic press.
- Evaluate the proportion of open references across different scholarly organizations.
- Track total registered DOI counts for university presses and scientific societies.
- Locate the geographic headquarters and registry member IDs of journal issuing bodies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/academic-data/publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "springer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Publisher name, such as Springer. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publishers",
  "count": 4,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "academic_data",
  "results": [
    {
      "attribution": "Metadata provided by Crossref (https://www.crossref.org); abstracts and full text excluded.",
      "collected_at": "2026-12-27T14:44:47+00:00",
      "current_dois_count": 5228,
      "license": "public_metadata",
      "location": "Princeton, NJ, United States",
      "member_id": "793",
      "name": "Springer Publishing Company",
      "open_references_ratio": 0.2725707727620505,
      "platform": "academic_data",
      "prefixes": [
        "10.20467"
      ],
      "rank": 1,
      "source": "crossref",
      "total_count": 4,
      "total_dois_count": 43168,
      "url": "https://api.crossref.org/members/793"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Name of the organization that registers DOIs. |
| `results[].member_id` | Unique registry identifier assigned to the organization. |
| `results[].location` | Geographic headquarters or operational location of the organization. |
| `results[].prefixes[]` | DOI prefixes assigned to and managed by the organization. |
| `results[].total_dois_count` | Total number of DOIs registered by the organization. |
| `results[].current_dois_count` | Number of recently active DOIs registered by the organization. |
| `results[].open_references_ratio` | Proportion of registered works that include open citation references, expressed as a decimal. |
| `next_page_token` | Cursor string used to retrieve the subsequent page of results, or null when at the end of the list. |

### Notes

- Provide keyword as a string containing the organization name to query.
- Omit page_token on the first call, then pass next_page_token into page_token to fetch subsequent pages.
- When next_page_token is null or pagination.has_more is false, no further records remain.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/academic-data/publishers.json`](../../../catalog/models/academic-data/publishers.json) · Store page: https://www.sandbase.ai/model/academic-data/publishers
