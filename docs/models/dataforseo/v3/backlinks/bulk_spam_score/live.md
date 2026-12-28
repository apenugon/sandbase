# DataForSEO Backlinks Bulk Spam Score API: pricing, parameters and code examples

`dataforseo/v3/backlinks/bulk_spam_score/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fbacklinks%2Fbulk_spam_score%2Flive#inspect)

**Price:** about $0.024072 per call · **Modes:** sync

Backlink spam scores for up to 1,000 domains, subdomains or pages.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.024072**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fbacklinks%2Fbulk_spam_score%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fbacklinks%2Fbulk_spam_score%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/backlinks/bulk_spam_score/live", "targets": ["nike.com", "adidas.com"]}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/backlinks/bulk_spam_score/live', {'targets': ['nike.com', 'adidas.com']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/backlinks/bulk_spam_score/live", {
  "targets": [
    "nike.com",
    "adidas.com"
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/backlinks/bulk_spam_score/live", sandbase.Params{
		"targets": []any{"nike.com", "adidas.com"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/backlinks/bulk_spam_score/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `targets` | array |  | Array of domains, subdomains or page URLs (up to 1,000).  |

## Details

This API returns a backlink spam score for each domain, subdomain or page URL you send. It needs a `targets` array with up to 1,000 entries.

### Use cases

- Screen a list of link prospects and drop domains with a high spam score before outreach.
- Compare the spam score of your own site against competitor domains.
- Check a batch of specific page URLs before you accept a guest post or link swap.
- Add a spam score column to a large domain list in one call.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/backlinks/bulk_spam_score/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["nike.com", "adidas.com"]}'
```

The result is returned in `outputs[0]`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `targets` | array | No | Array of domains, subdomains or page URLs (up to 1,000). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "status_code": 20000,
  "status_message": "Ok.",
  "tasks": [
    {
      "data": {
        "api": "backlinks",
        "function": "bulk_spam_score",
        "targets": [
          "nike.com"
        ]
      },
      "id": "11030828-2190-0482-0000-9450f4d2848b",
      "path": [
        "v3"
      ],
      "result": [
        {
          "items": [
            {
              "spam_score": 8,
              "target": "nike.com",
              "type": "backlinks_bulk_spam_score"
            }
          ],
          "items_count": 2
        }
      ],
      "result_count": 1,
      "status_code": 20000,
      "status_message": "Ok.",
      "time": "0.0469 sec."
    }
  ],
  "tasks_count": 1,
  "tasks_error": 0,
  "time": "0.0546 sec.",
  "version": "0.1.20261022"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `tasks[].result[].items[].target` | The domain, subdomain or page URL that was scored. It matches an entry from your `targets` array. |
| `tasks[].result[].items[].spam_score` | The spam score for the target as a number. In the example, `nike.com` returns `8` and `adidas.com` returns `22`. |
| `tasks[].result[].items[].type` | The item type. It is `backlinks_bulk_spam_score` for every row. |
| `tasks[].result[].items_count` | The number of scored items in the result. |
| `tasks[].data.targets` | The targets the task received, echoed back from your request. |
| `tasks[].id` | The unique task ID, in UUID-like format. |
| `tasks[].status_code / tasks[].status_message` | The task status. `20000` with `Ok.` means the task succeeded. |
| `tasks_count / tasks_error` | The number of tasks in the response and how many of them failed. |

### Notes

- Send domains such as `nike.com`, subdomains, or full page URLs in `targets`. You can mix them in one call.
- Read results from `tasks[].result[].items[]`. Each target gets one item.
- To see the full backlink profile of a target, call [DataForSEO Backlinks Summary](/apis/dataforseo/v3/backlinks/summary/live). For rank values on many targets, use [DataForSEO Backlinks Bulk Ranks](/apis/dataforseo/v3/backlinks/bulk_ranks/live).

### Pricing

Billed at the actual cost of each call, about $0.024072 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dataforseo/v3/backlinks/bulk_spam_score/live.json`](../../../../../../catalog/models/dataforseo/v3/backlinks/bulk_spam_score/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/backlinks/bulk_spam_score/live
