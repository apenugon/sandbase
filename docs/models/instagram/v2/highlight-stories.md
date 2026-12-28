# Instagram Highlight Stories API: pricing, parameters and code examples

`instagram/v2/highlight-stories` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv2%2Fhighlight-stories#inspect)

**Price:** $0.002 per call · **Modes:** sync

Returns all stories contained within a specific Instagram highlight using its unique identifier. Requires an existing highlight ID obtained from user highlight endpoints.

## Pricing

- **$0.002 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fhighlight-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fhighlight-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v2/highlight-stories", "highlight_id": "17895069621772257"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v2/highlight-stories', {'highlight_id': '17895069621772257'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v2/highlight-stories", {
  "highlight_id": "17895069621772257"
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
	result, err := c.Run(ctx, "instagram/v2/highlight-stories", sandbase.Params{
		"highlight_id": "17895069621772257",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v2/highlight-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `highlight_id` | string | yes | Highlight ID (with or without "highlight:" prefix)  |

## Details

Retrieve all story items in an Instagram highlight by providing the `highlight_id`.

### Use cases

- View media and details for stories featured in an account highlight.
- Archive content saved in curated profile highlights.
- Analyze historical stories preserved in public highlights.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v2/highlight-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"highlight_id": "17895069621772257"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `highlight_id` | string | Yes | Highlight ID (with or without "highlight:" prefix) |

### Notes

- Accepts `highlight_id` with or without the "highlight:" prefix.
- Obtain the required `highlight_id` from user highlights endpoints first.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Instagram Comment Replies (V2)](/apis/instagram/v2/comment-replies): Retrieves a paginated list of replies to an Instagram comment using the post URL or shortcode and the target comment ID.
- [Instagram General Search (V2)](/apis/instagram/v2/general-search): Returns Instagram search results matching a specified keyword, including media items, user profiles, and engagement statistics.
- [Instagram Hashtag Posts (V2)](/apis/instagram/v2/hashtag-posts): Returns posts associated with a specific hashtag.

---
Machine-readable: [`catalog/models/instagram/v2/highlight-stories.json`](../../../../catalog/models/instagram/v2/highlight-stories.json) · Store page: https://www.sandbase.ai/model/instagram/v2/highlight-stories
