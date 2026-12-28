# Web3.career Job Detail API: pricing, parameters and code examples

`web3-career/job-detail` · data API · Web3.career · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/web3-career.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=web3-career%2Fjob-detail#inspect)

**Price:** $0.01 per call · **Modes:** async

Fetch full details for a single job listing by URL. Returns the job title, company name, full description text, salary range, and application link.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fjob-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=web3-career%2Fjob-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web3-career/job-detail", "url": "https://web3.career/junior-crypto-analyst-trader-empire-assets/155554"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('web3-career/job-detail', {'url': 'https://web3.career/junior-crypto-analyst-trader-empire-assets/155554'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("web3-career/job-detail", {
  "url": "https://web3.career/junior-crypto-analyst-trader-empire-assets/155554"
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
	result, err := c.Run(ctx, "web3-career/job-detail", sandbase.Params{
		"url": "https://web3.career/junior-crypto-analyst-trader-empire-assets/155554",
	})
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

Same call via the path form: `POST /v1/api/web3-career/job-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The full URL of the job listing on web3.career (e.g., https://web3.career/senior-fullstack-engineer-backend-focus-rugsdotfun/150325).  |

## Details

Returns the full details of one job listing on web3.career. You pass the listing's full URL in `url`. The response includes the job title, company name, description text, salary text, and an application link.

### Use cases

- Pull the full description of a listing you found in a search so you can read the requirements.
- Collect the salary text and `apply_link` for a shortlist of Web3 jobs.
- Check which company posted a role and what it pays before you send an application.
- Store job details in an internal tracker or a job alert tool.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/web3-career/job-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://web3.career/junior-crypto-analyst-trader-empire-assets/155554"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The full URL of the job listing on web3.career (e.g., https://web3.career/senior-fullstack-engineer-backend-focus-rugsdotfun/150325). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "apply_link": "https://web3.career/i/0UTN1UTM",
    "company": "Empire Assets",
    "description": "Empire Assets is a young and rapidly developing company working in the field of …",
    "salary": "Compensation: $60k - $76k",
    "title": "Junior Crypto Analyst & Trader",
    "url": "https://web3.career/junior-crypto-analyst-trader-empire-assets/155554"
  },
  "status": "success"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.title` | Job title of the listing, for example `Junior Crypto Analyst & Trader`. |
| `data.company` | Name of the company that posted the job. |
| `data.description` | Description text of the job. It is a plain text string and can be long. |
| `data.salary` | Salary as shown on the listing, as one text string such as `Compensation: $60k - $76k`. It is not split into minimum and maximum values. |
| `data.apply_link` | Link to apply for the job. It is a web3.career redirect link. |
| `data.url` | The web3.career URL of the listing, the same value you sent in the request. |
| `status` | Result status of the call. It shows `success` when the listing was returned. |

### Notes

- Get listing URLs from [Web3.career Job Listings](/apis/web3-career/job-listings) or [Web3.career Search Jobs](/apis/web3-career/search-jobs).
- A listing URL ends with a numeric ID, for example `155554`.
- The call runs asynchronously. Poll the run endpoint until `status` is `completed`, then read `outputs[0].data`.

### Pricing

$0.01 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/web3-career/job-detail.json`](../../../catalog/models/web3-career/job-detail.json) · Store page: https://www.sandbase.ai/model/web3-career/job-detail
