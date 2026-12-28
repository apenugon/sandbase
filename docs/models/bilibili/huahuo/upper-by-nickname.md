# Bilibili Creator Search by Nickname API: pricing, parameters and code examples

`bilibili/huahuo/upper-by-nickname` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-by-nickname#inspect)

**Price:** $0.006 per call · **Modes:** sync

Search for Bilibili creators by full or partial nickname to retrieve their account identifiers, profile names, and avatars.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-by-nickname#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-by-nickname#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-by-nickname", "nickname": "大乾乾是顾乾宇"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-by-nickname', {'nickname': '大乾乾是顾乾宇'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-by-nickname", {
  "nickname": "大乾乾是顾乾宇"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-by-nickname", sandbase.Params{
		"nickname": "大乾乾是顾乾宇",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-by-nickname` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `nickname` | string | yes | Nickname.  |

## Details

This endpoint resolves Bilibili creator identities using a full or partial account nickname. It takes a nickname query string and returns matching member accounts containing their member ID, display name, and avatar image link. These details allow applications to verify creator accounts and locate specific channels on the platform.

### Use cases

- Resolve a creator's numeric member ID (MID) from their public screen name.
- Power autocomplete search bars in analytics platforms tracking video influencers.
- Verify channel identity and display details prior to ingesting creator statistics.
- Discover creator accounts when only a partial or fragmented nickname is known.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-by-nickname" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nickname": "大乾乾是顾乾宇"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `nickname` | string | Yes | Nickname. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "head_img": null,
    "mid": 359844033,
    "nickname": "大乾乾是顾乾宇"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | List of creator profiles matching the search query. |
| `[].head_img` | The URL of the creator's avatar image, or null if unavailable. |
| `[].mid` | The unique numeric member identifier (MID) of the creator. |
| `[].nickname` | The public display name of the creator account. |

### Notes

- The nickname parameter accepts either complete creator handles or partial name fragments.
- Results return as an array of matching profiles, which is empty when no creators match the query.
- The head_img property can return null if an avatar is missing or unavailable.
- The request schema does not include pagination parameters.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-by-nickname.json`](../../../../catalog/models/bilibili/huahuo/upper-by-nickname.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-by-nickname
