# TikTok Real msToken API: pricing, parameters and code examples

`tiktok/web/generate-real-ms-token` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fweb%2Fgenerate-real-ms-token#inspect)

**Price:** $0.001 per call · **Modes:** sync

Produces a real msToken for TikTok web requests. Accepts optional configuration parameters including browser type and randomized string data.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fgenerate-real-ms-token#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fgenerate-real-ms-token#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/web/generate-real-ms-token"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/web/generate-real-ms-token', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/web/generate-real-ms-token", {});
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
	result, err := c.Run(ctx, "tiktok/web/generate-real-ms-token", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/web/generate-real-ms-token` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `browser_type` | string |  | Browser Type  |
| `random_strData` | boolean |  | Random Strdata  |

## Details

This API returns a real `msToken` string for TikTok web requests. It needs no input, but you can pass `browser_type` and `random_strData` to change how the token is made.

### Use cases

- Add a fresh `msToken` to TikTok web requests that need one as a query parameter or cookie.
- Request a token for a specific browser type by setting `browser_type`.
- Test how `random_strData` changes the token you get back.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/web/generate-real-ms-token" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `browser_type` | string | No |  |
| `random_strData` | boolean | No |  |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "browser_type": null,
  "msToken": "DFJLzkge…",
  "random_strData": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `msToken` | The generated token string. Pass this value as the `msToken` in your TikTok web requests. |
| `browser_type` | Echoes the `browser_type` you sent. It is `null` when you leave the parameter out. |
| `random_strData` | Echoes the `random_strData` flag you sent. It is `false` in the sample call, where the parameter was not set. |

### Notes

- Both parameters are optional. An empty `{}` body returns a token.
- `browser_type` is a string and `random_strData` is a boolean.
- The token contains letters, digits, `-` and `_`. Copy it as is without extra encoding changes.
- For signed requests, pair the token with [TikTok Web X-Bogus Signature](/apis/tiktok/web/generate-xbogus) or [TikTok Web TTWID Identifier](/apis/tiktok/web/generate-ttwid).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok Video IDs from URLs (Batch)](/apis/tiktok/web/all-aweme-id): Resolves and extracts TikTok video IDs from a list of video URLs.
- [TikTok User Sec User ID Extractor](/apis/tiktok/web/all-sec-user-id): Returns a list of sec_user_id identifiers corresponding to TikTok user profile URLs.
- [TikTok Profile Unique IDs](/apis/tiktok/web/all-unique-id): Resolves a batch of TikTok user homepage links to retrieve their corresponding unique identifiers.

---
Machine-readable: [`catalog/models/tiktok/web/generate-real-ms-token.json`](../../../../catalog/models/tiktok/web/generate-real-ms-token.json) · Store page: https://www.sandbase.ai/model/tiktok/web/generate-real-ms-token
