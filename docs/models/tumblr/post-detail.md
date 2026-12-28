# Tumblr Post Details API: pricing, parameters and code examples

`tumblr/post-detail` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed content and engagement metrics for a single Tumblr post using its URL or identifier. Returns the full text, media links, tags, and interaction counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tumblr%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/post-detail", "url": "https://www.tumblr.com/nasa/835375445258141696"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/post-detail', {'url': 'https://www.tumblr.com/nasa/835375445258141696'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tumblr/post-detail", {
  "url": "https://www.tumblr.com/nasa/835375445258141696"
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
	result, err := c.Run(ctx, "tumblr/post-detail", sandbase.Params{
		"url": "https://www.tumblr.com/nasa/835375445258141696",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tumblr/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain.  |

## Details

This endpoint retrieves data for an individual Tumblr post. It requires a post URL or a blog name paired with a post ID. The result includes the post text, media links, tags, and note statistics.

### Use cases

- Archive text and media assets from specific posts for research.
- Monitor post engagement metrics such as likes and reblogs over time.
- Extract tags from posts to classify content across external databases.
- Inspect reply counts and interaction volume on high-traffic posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tumblr.com/nasa/835375445258141696"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain. |

### Notes

- Accepts standard post links such as https://www.tumblr.com/nasa/835375445258141696.
- Accepts blog and post ID combinations such as nasa/835375445258141696, which is required for blogs hosted on custom domains.
- The note_count metric reflects the sum of all likes, reblogs, and replies.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/post-detail.json`](../../../catalog/models/tumblr/post-detail.json) · Store page: https://www.sandbase.ai/model/tumblr/post-detail
