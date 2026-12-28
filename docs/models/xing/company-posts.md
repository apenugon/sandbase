# XING Company Posts API: pricing, parameters and code examples

`xing/company-posts` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fcompany-posts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent feed posts from a designated organization's XING profile page. Takes a company slug or page URL and returns post text, timestamps, and company identifiers.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=20 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(20.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fcompany-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fcompany-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/company-posts", "company": "https://www.xing.com/pages/sap"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/company-posts', {'company': 'https://www.xing.com/pages/sap'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xing/company-posts", {
  "company": "https://www.xing.com/pages/sap"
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
	result, err := c.Run(ctx, "xing/company-posts", sandbase.Params{
		"company": "https://www.xing.com/pages/sap",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xing/company-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. default `20`; range 1–20 |
| `company` | string | yes | A company short name or XING page link, such as sap or https://www.xing.com/pages/sap; company_directory gives short names in slug.  |

## Details

This API retrieves the most recent feed posts from a specific company page on XING. It requires a company short name or full profile URL, along with an optional row limit. Results include post text content, timestamps, and organizational details.

### Use cases

- Monitor competitor activity and corporate announcements on XING.
- Aggregate business feed updates into central company intelligence dashboards.
- Track recruitment marketing messages and talent acquisition campaigns.
- Analyze topic frequency and engagement themes across corporate profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/company-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "https://www.xing.com/pages/sap"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | A company short name or XING page link, such as sap or https://www.xing.com/pages/sap; company_directory gives short names in slug. |
| `limit` | integer | No | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_posts",
  "count": 10,
  "platform": "xing",
  "results": [
    {
      "company_name": "SAP",
      "company_slug": "sap",
      "company_url": "https://www.xing.com/pages/sap",
      "id": "38368835.83d76f",
      "platform": "xing",
      "posted_at": "2024-12-19T06:52:07+00:00",
      "text": "Neues Jahr, neue Kanäle – ab sofort finden Sie alle unsere Neuigkeiten auf LinkedIn (https://sap.to/6001QFxqz) und im SAP News Center (https://sap.to/6008QFx..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of posts returned in the response. |
| `results[].id` | The unique identifier for the specific post. |
| `results[].company_name` | The display name of the company. |
| `results[].company_slug` | The short name identifier used in the company profile path. |
| `results[].company_url` | The web address of the company profile page hosting the post. |
| `results[].posted_at` | The date and time when the post appeared, in ISO 8601 format. |
| `results[].text` | The full text body and links contained in the post. |

### Notes

- Accepts either a company slug (such as 'sap') or a full URL (such as 'https://www.xing.com/pages/sap').
- Returns up to 20 posts in a single response, with no subsequent page tokens available.
- Individual posts do not have direct standalone links, so company_url points to the parent profile page.

### Pricing

$0.045 per block of 20 rows: the default 20 rows cost $0.045, up to 20 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/company-posts.json`](../../../catalog/models/xing/company-posts.json) · Store page: https://www.sandbase.ai/model/xing/company-posts
