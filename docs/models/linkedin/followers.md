# LinkedIn Follower Count API: pricing, parameters and code examples

`linkedin/followers` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/linkedin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Ffollowers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up the total follower count and profile metadata for a LinkedIn personal profile or company page using an account handle or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/followers", "username": "company/openai"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/followers', {'username': 'company/openai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/followers", {
  "username": "company/openai"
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
	result, err := c.Run(ctx, "linkedin/followers", sandbase.Params{
		"username": "company/openai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `channel` | string |  | The followers action accepts an account path input, though the required username parameter takes precedence. This action returns a follower count object and does not export channel member lists.  |
| `username` | string | yes | Specifies the username handle from a LinkedIn /in/ profile path or a full personal profile URL for person_profile, or an account path for followers. In the followers action, it returns the total follower count rather…  |

## Details

This endpoint returns the aggregate follower count and public profile details for a target LinkedIn account. It requires an account path, handle, or full profile URL as input. The response provides numerical counts and precision status rather than an exported list of individual followers.

### Use cases

- Track audience growth metrics for competitor company pages over time.
- Verify influencer audience reach before scheduling marketing collaborations.
- Feed business intelligence dashboards with organizational follower metrics.
- Benchmark brand reach against industry peers across corporate LinkedIn pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "company/openai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the username handle from a LinkedIn /in/ profile path or a full personal profile URL for person_profile, or an account path for followers. In the followers action, it returns the total follower count rather than a list of followers. |
| `channel` | string | No | The followers action accepts an account path input, though the required username parameter takes precedence. This action returns a follower count object and does not export channel member lists. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers",
  "platform": "linkedin",
  "results": {
    "follower_count": 12508506,
    "id": "company/openai",
    "platform": "linkedin",
    "precision": "exact",
    "url": "https://www.linkedin.com/company/openai",
    "username": "company/openai"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the endpoint. |
| `platform` | The name of the target social media platform. |
| `results.follower_count` | The total number of followers tracking the profile or page. |
| `results.id` | The account identifier or relative path used to retrieve the data. |
| `results.precision` | The accuracy indicator of the reported count, such as exact. |
| `results.url` | The canonical web URL of the LinkedIn profile or organization page. |
| `results.username` | The username handle or profile path string. |

### Notes

- Accepts LinkedIn handle strings, company paths like 'company/openai', or full profile URLs.
- Returns aggregate follower counts only and does not output individual follower profiles or subscriber lists.
- The precision field indicates whether the returned count is exact and may be absent in certain responses.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/linkedin/followers.json`](../../../catalog/models/linkedin/followers.json) · Store page: https://www.sandbase.ai/model/linkedin/followers
