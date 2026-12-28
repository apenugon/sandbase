# Web3.career Web3 Salaries API: pricing, parameters and code examples

`web3-career/web3-salaries` · data API · Web3.career · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/web3-career.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=web3-career%2Fweb3-salaries#inspect)

**Price:** $0.01 per call · **Modes:** async

Fetch average salaries for various Web3 roles. Returns a list of roles with their average salary and a link to the role's detail page.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fweb3-salaries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fweb3-salaries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web3-career/web3-salaries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('web3-career/web3-salaries', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("web3-career/web3-salaries", {});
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
	result, err := c.Run(ctx, "web3-career/web3-salaries", sandbase.Params{})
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

Same call via the path form: `POST /v1/api/web3-career/web3-salaries` with the body above minus `model`.

## Details

Returns a list of Web3 job roles from Web3.career, each with an average salary and a link to the role's detail page. The API takes no input, so you send an empty JSON object.

### Use cases

- Compare average pay across Web3 roles such as Unity Developer and Flutter Developer.
- Build a salary table for a Web3 hiring guide or career site.
- Check a role's average salary before you set a pay range for a job offer.
- Collect role names and detail page links to feed a crawler or a content pipeline.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/web3-career/web3-salaries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "salaries": [
      {
        "average_salary": "$130k",
        "role": "Unity Developer",
        "url": "https://web3.career/web3-salaries/unity-developer"
      }
    ]
  },
  "status": "success"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.salaries[]` | One entry per Web3 role in the list. |
| `data.salaries[].role` | Name of the job role, for example `Unity Developer`. |
| `data.salaries[].average_salary` | Average salary for the role as a short text string, for example `$130k`. It includes a dollar sign and a `k` suffix, so parse it before you do math. |
| `data.salaries[].url` | Link to the Web3.career salary page for that role. |
| `status` | Shows `success` when the call worked. |

### Notes

- The API has no parameters. Send `{}` as the request body.
- `average_salary` is a string, not a number. Strip the `$` and convert `k` to thousands if you need a numeric value.
- To look at open positions, call [Web3.career Job Listings](/apis/web3-career/job-listings) or [Web3.career Search Jobs](/apis/web3-career/search-jobs).

### Pricing

$0.01 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/web3-career/web3-salaries.json`](../../../catalog/models/web3-career/web3-salaries.json) · Store page: https://www.sandbase.ai/model/web3-career/web3-salaries
