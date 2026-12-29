# Reddit Subreddit Rules API: pricing, parameters and code examples

`reddit/subreddit-rules` · data API · Reddit · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reddit.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reddit%2Fsubreddit-rules#inspect)

**Price:** variable (reference: $0.00282) · **Modes:** sync

Get posting and commenting rules for a specified subreddit, including rule titles, detailed descriptions, and target scopes.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00282**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fsubreddit-rules#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fsubreddit-rules#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reddit/subreddit-rules", "subreddit": "python"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reddit/subreddit-rules', {'subreddit': 'python'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reddit/subreddit-rules", {
  "subreddit": "python"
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
	result, err := c.Run(ctx, "reddit/subreddit-rules", sandbase.Params{
		"subreddit": "python",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/reddit/subreddit-rules` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `subreddit` | string | yes | Subreddit name without r/ (e.g. "python"), or its reddit.com link.  |

## Details

This endpoint retrieves the moderation rules configured for a specific Reddit community. It takes a subreddit name or URL as input. The response provides each rule's title, full description, and target content type.

### Use cases

- Pre-checking user submissions against community guidelines before submission.
- Auditing moderation policies across multiple related communities.
- Displaying community guidelines inside custom Reddit reader applications.
- Powering moderation bots that need to quote rule text directly to users.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reddit/subreddit-rules" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subreddit": "python"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `subreddit` | string | Yes | Subreddit name without r/ (e.g. "python"), or its reddit.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "rules": [
      {
        "description": "Due to an increase of showcases featuring AI content such as working with multiple AI models or wrappers around APIs, this is no longer allowed. Please post ...",
        "kind": "link",
        "title": "No showcase posts"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether rules were successfully retrieved for the subreddit. |
| `data` | Container object holding the subreddit rule data. |
| `data.rules[]` | List of individual rules set by the community moderators. |
| `data.rules[].title` | The headline or short title of the rule. |
| `data.rules[].description` | The full detailed explanation and instructions for the rule. |
| `data.rules[].kind` | The content type the rule targets, such as post links or comments. |

### Notes

- The subreddit parameter accepts either a bare subreddit name without the r/ prefix or a full reddit.com link.
- The kind field differentiates whether a rule applies to post submissions, comments, or all content.
- If a subreddit does not exist or has no defined rules, found returns false or rules returns an empty list.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00282 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reddit/subreddit-rules.json`](../../../catalog/models/reddit/subreddit-rules.json) · Store page: https://www.sandbase.ai/model/reddit/subreddit-rules
