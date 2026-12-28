# Bilibili BV to AID Converter API: pricing, parameters and code examples

`bilibili/web/bv-to-aid` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fbv-to-aid#inspect)

**Price:** $0.001 per call · **Modes:** sync

Converts a Bilibili BV identifier to its corresponding numeric AID value. Input the target video BV string to return the legacy video identifier.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbv-to-aid#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbv-to-aid#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/bv-to-aid", "bv_id": "BV1M1421t7hT"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/bv-to-aid', {'bv_id': 'BV1M1421t7hT'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/bv-to-aid", {
  "bv_id": "BV1M1421t7hT"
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
	result, err := c.Run(ctx, "bilibili/web/bv-to-aid", sandbase.Params{
		"bv_id": "BV1M1421t7hT",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/bv-to-aid` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bv_id` | string | yes | Video id  |

## Details

Returns the numeric AID for a Bilibili video. You send the video's BV identifier in `bv_id`, for example `BV1M1421t7hT`. The response is a single integer.

### Use cases

- Convert a BV string taken from a Bilibili video URL into its numeric AID.
- Normalize a list of mixed BV identifiers into numeric AIDs before storing them in a database.
- Match BV identifiers from one dataset against records in another dataset that keys videos by AID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/bv-to-aid" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bv_id": "BV1M1421t7hT"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bv_id` | string | Yes | Video id |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
1556386640
```

### Response fields

| Field | Meaning |
|---|---|
| `$` | The numeric AID of the video. This is the legacy numeric video identifier that matches the BV string you sent. |
| `$` | The value is a bare integer. No object or field names wrap it, so there are no keys to read. |
| `$` | For the sample input `BV1M1421t7hT`, the value is `1556386640`. |

### Notes

- Pass the BV string exactly as it appears in the video link, including the `BV` prefix and letter case.
- The body is a plain number, not a JSON object, so read it directly instead of looking up a key.
- To get video metadata for the same video, call [Bilibili Video Details](/apis/bilibili/web/one-video) or [Bilibili Web Video Details](/apis/bilibili/web/video-detail).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Bilibili Streaming Areas](/apis/bilibili/web/all-live-areas): Returns the complete list of streaming broadcast areas and categories on Bilibili.
- [Bilibili User Collection Folders](/apis/bilibili/web/collect-folders): Returns the collection folders owned by a specific Bilibili user.
- [Bilibili Comprehensive Popular Videos](/apis/bilibili/web/com-popular): Returns a comprehensive list of trending videos on Bilibili, including video metadata, author details, and engagement statistics across pages.

---
Machine-readable: [`catalog/models/bilibili/web/bv-to-aid.json`](../../../../catalog/models/bilibili/web/bv-to-aid.json) · Store page: https://www.sandbase.ai/model/bilibili/web/bv-to-aid
