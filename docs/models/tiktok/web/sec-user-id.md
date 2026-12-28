# TikTok Profile Sec User ID API: pricing, parameters and code examples

`tiktok/web/sec-user-id` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fweb%2Fsec-user-id#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns the internal TikTok sec_user_id string for a specified user homepage URL. This identifier serves as a key parameter for downstream TikTok web endpoints.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fsec-user-id#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fweb%2Fsec-user-id#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/web/sec-user-id", "url": "https://www.tiktok.com/@tiktok"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/web/sec-user-id', {'url': 'https://www.tiktok.com/@tiktok'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/web/sec-user-id", {
  "url": "https://www.tiktok.com/@tiktok"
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
	result, err := c.Run(ctx, "tiktok/web/sec-user-id", sandbase.Params{
		"url": "https://www.tiktok.com/@tiktok",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/web/sec-user-id` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | User homepage link  |

## Details

Returns the `sec_user_id` string for a TikTok user. You send the full profile homepage link in `url`, for example `https://www.tiktok.com/@tiktok`.

### Use cases

- Convert a profile link into the `sec_user_id` that other TikTok web endpoints ask for.
- Store a stable user key for each creator you track by profile link.
- Prepare the input for profile, post list, or follower list calls.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/web/sec-user-id" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@tiktok"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | User homepage link |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
"MS4wLjABAAAAv7iSuuXDJGDvJkmH_vz1qkDZYo1apxgzaxdBSeIuPiM"
```

### Response fields

| Field | Meaning |
|---|---|
| `$` | The whole body is one JSON string. It is the `sec_user_id` of the profile in `url`. There is no wrapper object and there are no other keys. |
| `$[0:8]` | The first 8 characters of the string. In the example they are `MS4wLjAB`. |
| `$[8:]` | The rest of the string after the first 8 characters. Keep the full value together and pass it unchanged to other endpoints. |

### Notes

- The body is a bare string, not an object. Read it directly instead of looking for a field name.
- Send a full homepage link in the form `https://www.tiktok.com/@username`.
- To resolve many profile links in one call, use [TikTok User Sec User ID Extractor](/apis/tiktok/web/all-sec-user-id).
- To get the user ID from a profile link instead, use [TikTok User ID from Profile Link](/apis/tiktok/web/user-id).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok Video IDs from URLs (Batch)](/apis/tiktok/web/all-aweme-id): Resolves and extracts TikTok video IDs from a list of video URLs.
- [TikTok User Sec User ID Extractor](/apis/tiktok/web/all-sec-user-id): Returns a list of sec_user_id identifiers corresponding to TikTok user profile URLs.
- [TikTok Profile Unique IDs](/apis/tiktok/web/all-unique-id): Resolves a batch of TikTok user homepage links to retrieve their corresponding unique identifiers.

---
Machine-readable: [`catalog/models/tiktok/web/sec-user-id.json`](../../../../catalog/models/tiktok/web/sec-user-id.json) · Store page: https://www.sandbase.ai/model/tiktok/web/sec-user-id
