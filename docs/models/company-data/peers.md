# Company Data Peers and Competitors API: pricing, parameters and code examples

`company-data/peers` · data API · Company Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-data%2Fpeers#inspect)

**Price:** $0.03 per run in this example (actual price may vary) · **Modes:** sync

List peer companies and market competitors for a target company domain.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.03 |
| limit=10 | 0.03 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.03 * Math.ceil(Math.min(10.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-data%2Fpeers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-data%2Fpeers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-data/peers", "domain": "stripe.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-data/peers', {'domain': 'stripe.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-data/peers", {
  "domain": "stripe.com"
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
	result, err := c.Run(ctx, "company-data/peers", sandbase.Params{
		"domain": "stripe.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-data/peers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. default `10`; range 1–10 |
| `domain` | string | yes | A company domain or website link, such as stripe.com or https://www.notion.com/; the scheme, www. and any path are removed. Anything that is not a domain is rejected.  |

## Details

This endpoint returns competitor profiles matched to a given company website. It requires a company domain or URL and accepts an optional limit parameter to control the number of results. Each result provides the competitor's name, website domain, and business summary.

### Use cases

- Identify direct market rivals when evaluating a prospective vendor or partner.
- Enrich CRM account records with lists of alternative solution providers.
- Map competitive landscapes across specific software and service sectors.
- Discover sales prospects by finding peers of existing high-value customers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-data/peers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "stripe.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | A company domain or website link, such as stripe.com or https://www.notion.com/; the scheme, www. and any path are removed. Anything that is not a domain is rejected. |
| `limit` | integer | No | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "peers",
  "count": 10,
  "platform": "company_data",
  "results": [
    {
      "description": "Adyen (AMS: ADYEN) is the financial technology platform of choice for leading companies. By providing end-to-end payments capabilities, data-driven insights,...",
      "domain": "adyen.com",
      "name": "Adyen",
      "platform": "company_data"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of operation executed. |
| `count` | The number of company records returned. |
| `platform` | The internal platform identifier. |
| `results` | The list of competitor and peer company records. |
| `results[].name` | The operating name of the peer company. |
| `results[].domain` | The primary website domain of the peer company. |
| `results[].description` | The company's self-reported summary. |
| `results[].platform` | The platform identifier associated with the specific result. |

### Notes

- The domain input accepts raw domain names or full URLs; schemes, www prefixes, and paths are stripped automatically.
- The limit parameter accepts an integer from 1 to 10, defaulting to 10.
- Inputs that cannot be parsed into a valid domain are rejected.

### Pricing

$0.03 per block of 10 rows: the default 10 rows cost $0.03, up to 10 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-data/peers.json`](../../../catalog/models/company-data/peers.json) · Store page: https://www.sandbase.ai/model/company-data/peers
