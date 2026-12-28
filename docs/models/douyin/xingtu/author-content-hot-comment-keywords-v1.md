# Douyin Xingtu Author Hot Comment Keywords API: pricing, parameters and code examples

`douyin/xingtu/author-content-hot-comment-keywords-v1` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fxingtu%2Fauthor-content-hot-comment-keywords-v1#inspect)

**Price:** $0.02 per call · **Modes:** sync

Returns hot comment keywords from content produced by a Douyin Xingtu creator. Queries data using the creator's KOL identifier.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu%2Fauthor-content-hot-comment-keywords-v1#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu%2Fauthor-content-hot-comment-keywords-v1#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/xingtu/author-content-hot-comment-keywords-v1", "kolId": "7048929565493690398"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/xingtu/author-content-hot-comment-keywords-v1', {'kolId': '7048929565493690398'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/xingtu/author-content-hot-comment-keywords-v1", {
  "kolId": "7048929565493690398"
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
	result, err := c.Run(ctx, "douyin/xingtu/author-content-hot-comment-keywords-v1", sandbase.Params{
		"kolId": "7048929565493690398",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/xingtu/author-content-hot-comment-keywords-v1` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kolId` | string | yes | User kolId, can be obtained from the following interfaces: `douyin/xingtu/xingtu-kolid-by-uid`; `douyin/xingtu/xingtu-kolid-by-sec-user-id`; `douyin/xingtu/xingtu-kolid-by-unique-id`  |

## Details

Returns hot comment keywords from the content of a Douyin Xingtu creator. It needs one input, the creator's `kolId`.

### Use cases

- Check which topics and products viewers mention most in comments on a creator's videos.
- Compare keyword numbers across several creators before choosing who to sponsor.
- Spot recurring product terms, such as ingredients, that audiences link to a creator's content.
- Feed the keywords and their numbers into a word cloud or a report on audience interests.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/xingtu/author-content-hot-comment-keywords-v1" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kolId": "7048929565493690398"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kolId` | string | Yes | User kolId, can be obtained from the following interfaces: `douyin/xingtu/xingtu-kolid-by-uid`; `douyin/xingtu/xingtu-kolid-by-sec-user-id`; `douyin/xingtu/xingtu-kolid-by-unique-id` |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base_resp": {
    "status_code": 0,
    "status_message": ""
  },
  "keyword_item_distribution": {
    "25岁": 4,
    "女人": 4,
    "维c": 4,
    "胶原蛋白肽": 4,
    "虾青素": 4
  },
  "keyword_map": {
    "25岁": 4,
    "女人": 4,
    "女王": 4,
    "维c": 12,
    "胶原蛋白肽": 4,
    "虾青素": 8
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `keyword_map` | Object that maps each hot comment keyword to a number. The keyword is the key and the number is the value. |
| `keyword_item_distribution` | Object with the same shape as `keyword_map`: keyword as key, number as value. It holds a smaller set of keywords, and the numbers can differ from those in `keyword_map`. |
| `base_resp.status_code` | Status code of the response. `0` means the call succeeded. |
| `base_resp.status_message` | Status text of the response. It is an empty string when the call succeeds. |

### Notes

- The keywords are dynamic object keys, not a list. Read each key as the keyword and its value as the number.
- Get `kolId` from [Douyin XingTu KOL ID by User ID](/apis/douyin/xingtu/xingtu-kolid-by-uid), [Douyin XingTu kolId Lookup](/apis/douyin/xingtu/xingtu-kolid-by-sec-user-id), or the lookup by unique ID.
- For a token-based view of the comments, call [Douyin Xingtu Author Hot Comment Tokens (Xingtu)](/apis/douyin/xingtu/author-hot-comment-tokens-v1).

### Pricing

$0.02 per successful call. Failed calls are not charged.

### Related APIs

- [Douyin Xingtu Author Hot Comment Tokens (Xingtu)](/apis/douyin/xingtu/author-hot-comment-tokens-v1): Returns hot comment tokens for a Douyin Xingtu creator based on the specified creator ID.
- [Douyin Xingtu KOL Audience Portrait (V1)](/apis/douyin/xingtu/kol-audience-portrait-v1): Returns audience demographic and portrait insights for a Douyin Xingtu creator.
- [Douyin XingTu KOL Profile](/apis/douyin/xingtu/kol-base-info-v1): Get the XingTu (Douyin creator marketplace) profile of a KOL: followers, location, category tags, online status and available collaboration types.

---
Machine-readable: [`catalog/models/douyin/xingtu/author-content-hot-comment-keywords-v1.json`](../../../../catalog/models/douyin/xingtu/author-content-hot-comment-keywords-v1.json) · Store page: https://www.sandbase.ai/model/douyin/xingtu/author-content-hot-comment-keywords-v1
