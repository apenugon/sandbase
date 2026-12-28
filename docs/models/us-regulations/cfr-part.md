# US Regulations CFR Part Text API: pricing, parameters and code examples

`us-regulations/cfr-part` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fcfr-part#inspect)

**Price:** $0.031667 per run in this example (actual price may vary) · **Modes:** sync

Get ordered regulatory section text within a specified Code of Federal Regulations title and part.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.031667 |
| limit=50 | 0.031667 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.031667 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fcfr-part#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fcfr-part#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/cfr-part", "cfr_title": 21, "part": "701"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/cfr-part', {'cfr_title': 21, 'part': '701'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/cfr-part", {
  "cfr_title": 21,
  "part": "701"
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
	result, err := c.Run(ctx, "us-regulations/cfr-part", sandbase.Params{
		"cfr_title": 21,
		"part": "701",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/cfr-part` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `part` | string | yes | A CFR part number such as 701, the part on cfr_search rows. An unknown part returns an empty result.  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. default `50`; range 1–50 |
| `cfr_title` | integer | yes | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name.  |

## Details

This endpoint returns the full text of sections within a specific CFR part in sequential order. It requires a CFR title number between 1 and 50 and a valid part identifier string.

### Use cases

- Review cosmetic labeling standards outlined in Title 21 Part 701.
- Extract full part-level regulatory language for internal compliance systems.
- Audit sequential section rules for commerce and foreign trade operations.
- Display complete regulation texts inside legal research tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/cfr-part" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cfr_title": 21, "part": "701"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cfr_title` | integer | Yes | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name. |
| `part` | string | Yes | A CFR part number such as 701, the part on cfr_search rows. An unknown part returns an empty result. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cfr_part",
  "count": 10,
  "platform": "us_regulations",
  "results": [
    {
      "attribution": "Full regulatory text parsed from official U.S. Government Publishing Office GovInfo bulk XML (https://www.govinfo.gov/bulkdata/ECFR).",
      "cfr_title": 21,
      "heading": "§ 701.1   Misbranding.",
      "is_truncated": false,
      "license": "US-Public-Domain",
      "part": "701",
      "platform": "us_regulations",
      "rank": 1,
      "section": "701.1",
      "source": "govinfo",
      "text": "(a) Among representations in labeling of a cosmetic which render such cosmetic misbranded is a false or misleading representation with respect to another cos...",
      "updated_at": "2026-12-23",
      "xml_url": "https://www.govinfo.gov/bulkdata/ECFR/title-21/ECFR-title21.xml"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of regulatory sections returned in the current response. |
| `results[].cfr_title` | CFR title number associated with the section. |
| `results[].part` | CFR part number containing the section. |
| `results[].section` | Specific section identifier within the CFR part. |
| `results[].heading` | Section symbol, number, and title text. |
| `results[].text` | Full regulatory text of the section. |
| `results[].is_truncated` | Indicates whether the returned section text was cut off due to length caps. |
| `results[].rank` | Sequential order index of the section within the specified part. |
| `results[].updated_at` | Date stamp showing when the regulation entry was recorded. |

### Notes

- Requires a CFR title integer from 1 to 50 and a part string such as "701".
- Returns up to 50 sections per call, with each section capped at 25,000 characters.
- Queries for unknown part numbers yield an empty results array.

### Pricing

$0.031667 per block of 50 rows: the default 50 rows cost $0.031667, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/cfr-part.json`](../../../catalog/models/us-regulations/cfr-part.json) · Store page: https://www.sandbase.ai/model/us-regulations/cfr-part
