# Glassdoor Companies API: pricing, parameters and code examples

`glassdoor/companies` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/glassdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=glassdoor%2Fcompanies#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and headquarters.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fcompanies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fcompanies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/companies", "q": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/companies', {'q': 'nvidia'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("glassdoor/companies", {
  "q": "nvidia"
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
	result, err := c.Run(ctx, "glassdoor/companies", sandbase.Params{
		"q": "nvidia",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/glassdoor/companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Parameter defines the name of the company to search for, like the company search box of Glassdoor (e.g., `Google` or `bank`). Without it, Glassdoor lists the companies with the most reviews.  |
| `page` | string |  | Parameter defines the page number of the results (e.g., `1` (default) is the first page of results, `2` is the 2nd page of results, etc.). Each page has up to `10` companies.  |
| `location` | string |  | Parameter defines the location of the companies' offices: a city, state or country (e.g., `New York, NY`, `Texas`, or `Germany`). We use the first location Glassdoor suggests with that name, or else its first…  |
| `min_rating` | string |  | Parameter defines the minimum overall Glassdoor rating of the companies, from `1` to `4` (e.g., `4` for companies rated 4.0 and up).  |
| `json_restrictor` | string |  | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details.  |

## Details

Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and headquarters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "nvidia"}'
```

The result is returned in `outputs[0].data` as structured JSON.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Parameter defines the name of the company to search for, like the company search box of Glassdoor (e.g., `Google` or `bank`). Without it, Glassdoor lists the companies with the most reviews. |
| `location` | string | No | Parameter defines the location of the companies' offices: a city, state or country (e.g., `New York, NY`, `Texas`, or `Germany`). We use the first location Glassdoor suggests with that name, or else its first suggestion. Like on Glassdoor,  |
| `min_rating` | string | No | Parameter defines the minimum overall Glassdoor rating of the companies, from `1` to `4` (e.g., `4` for companies rated 4.0 and up). |
| `page` | string | No | Parameter defines the page number of the results (e.g., `1` (default) is the first page of results, `2` is the 2nd page of results, etc.). Each page has up to `10` companies. |
| `json_restrictor` | string | No | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details. |

### Pricing

$0.010 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/companies.json`](../../../catalog/models/glassdoor/companies.json) · Store page: https://www.sandbase.ai/model/glassdoor/companies
