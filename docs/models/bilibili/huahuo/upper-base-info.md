# Bilibili Creator Profile Details API: pricing, parameters and code examples

`bilibili/huahuo/upper-base-info` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-base-info#inspect)

**Price:** $0.006 per call · **Modes:** sync

Get basic identity information, MCN organization affiliation, and supported collaboration formats for a Bilibili creator using their member ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-base-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-base-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-base-info", "mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-base-info', {'mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-base-info", {
  "mid": 359844033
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-base-info", sandbase.Params{
		"mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-base-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mid` | integer | yes | Mid.  |

## Details

This endpoint returns profile information for a specified Bilibili creator, including their avatar URL, nickname, and affiliated MCN ID. It also lists the numeric flags for commercial collaboration formats enabled on the account. Requests require the creator's numeric member ID.

### Use cases

- Verify creator account names and avatars when cataloging influencer databases.
- Check whether a creator is affiliated with a specific MCN organization.
- Filter creators by their supported sponsorship and commercial partnership formats.
- Map internal partner records to official Bilibili member identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-base-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mid` | integer | Yes | Mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "head_img": "https://i0.hdslb.com/bfs/face/f42f8da945b08e70351a03b26f409c048135ad93.jpg",
  "mcn_id": 207450595,
  "nickname": "大乾乾是顾乾宇",
  "state_types": [
    4
  ],
  "upper_mid": 359844033
}
```

### Response fields

| Field | Meaning |
|---|---|
| `head_img` | Direct URL to the creator's profile picture. |
| `mcn_id` | Identifier for the MCN organization representing the creator. |
| `nickname` | Display name of the creator. |
| `state_types[]` | Numeric code indicating an accepted commercial collaboration format. |
| `upper_mid` | Unique Bilibili member identifier (UID) for the creator. |

### Notes

- The input mid must be a valid integer corresponding to a Bilibili user ID.
- The state_types field contains a list of integers representing distinct cooperation modes.
- If a creator is not signed with an agency, mcn_id may return 0 or default values.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-base-info.json`](../../../../catalog/models/bilibili/huahuo/upper-base-info.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-base-info
