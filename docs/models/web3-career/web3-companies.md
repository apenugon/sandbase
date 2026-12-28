# Web3.career Web3 Companies API: pricing, parameters and code examples

`web3-career/web3-companies` · data API · Web3.career · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/web3-career.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=web3-career%2Fweb3-companies#inspect)

**Price:** $0.01 per call · **Modes:** async

Fetch a paginated list of Web3 companies hiring on the platform. Each company includes its name and profile page URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fweb3-companies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fweb3-companies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web3-career/web3-companies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('web3-career/web3-companies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("web3-career/web3-companies", {});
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
	result, err := c.Run(ctx, "web3-career/web3-companies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/web3-career/web3-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page number for pagination. range -9007199254740991–9007199254740991 |

## Details

Returns a page of Web3 companies that are hiring on Web3.career. Each company has a name and a profile page URL. The only input is an optional `page` number.

### Use cases

- Build a list of crypto employers to target for outreach or recruiting research.
- Track which companies appear on the first pages of the Web3.career company directory.
- Collect company profile URLs to feed a scraper or a CRM import.
- Match company names against your own watchlist of exchanges and protocols.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/web3-career/web3-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | integer | No | Page number for pagination. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "companies": [
      {
        "name": "Binance",
        "url": "https://web3.career/web3-companies/binance"
      }
    ],
    "page": "1"
  },
  "status": "success"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.companies[]` | List of companies on the requested page. |
| `data.companies[].name` | Company name as shown on Web3.career, for example `Binance`. |
| `data.companies[].url` | Link to the company profile page on Web3.career. The last part of the path looks like a slug, for example `crypto-com`. |
| `data.page` | Page number of this result, returned as a string such as `"1"`. |
| `status` | Result status of the call. `success` means the data was returned. |

### Notes

- Send `page` to move through the list. The request without `page` returned page `1`.
- To see open roles for a company, call [Web3.career Company Jobs](/apis/web3-career/company-jobs).
- To browse all open roles instead of companies, use [Web3.career Job Listings](/apis/web3-career/job-listings).

### Pricing

$0.01 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/web3-career/web3-companies.json`](../../../catalog/models/web3-career/web3-companies.json) · Store page: https://www.sandbase.ai/model/web3-career/web3-companies
