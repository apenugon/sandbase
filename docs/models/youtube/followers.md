# YouTube Channel Subscriber Counts API: pricing, parameters and code examples

`youtube/followers` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Ffollowers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up aggregate subscriber numbers and profile identifiers for a YouTube channel by handle, channel ID, or channel link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/followers", "username": "@NASA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/followers', {'username': '@NASA'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/followers", {
  "username": "@NASA"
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
	result, err := c.Run(ctx, "youtube/followers", sandbase.Params{
		"username": "@NASA",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `channel` | string |  | A compatibility alias for specifying a channel handle. Full /channel/UC... URLs may fail to parse across helper utilities, so prefer passing a handle or using the URL parameter explicitly provided by the action.  |
| `username` | string | yes | The channel handle (optional leading @) required by the followers and shorts actions; followers also accepts a channel ID starting with UC or a channel link. The followers action returns aggregate subscriber counts…  |

## Details

This endpoint returns aggregate subscriber counts and core channel metadata for a specified YouTube channel. It accepts a channel handle, a UC channel ID, or a direct channel link. Output includes subscriber metrics along with an indicator of count approximation.

### Use cases

- Track aggregate subscriber metrics for competitor benchmarking.
- Verify channel IDs and canonical links from creator handles.
- Audit audience size across multiple YouTube channels.
- Display channel subscriber numbers on external reporting dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "@NASA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The channel handle (optional leading @) required by the followers and shorts actions; followers also accepts a channel ID starting with UC or a channel link. The followers action returns aggregate subscriber counts rather than user lists. The shorts action prioritizes handles and does not treat UC... channel IDs as identical identifiers. |
| `channel` | string | No | A compatibility alias for specifying a channel handle. Full /channel/UC... URLs may fail to parse across helper utilities, so prefer passing a handle or using the URL parameter explicitly provided by the action. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers",
  "platform": "youtube",
  "results": {
    "channel_id": "UCLA_DiR1FfKNvjuUpBHmylQ",
    "display_name": "NASA",
    "follower_count": 15200000,
    "follower_count_estimated": true,
    "id": "NASA",
    "platform": "youtube",
    "precision": "approximate",
    "url": "https://www.youtube.com/@NASA",
    "username": "NASA"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed for the request. |
| `platform` | The target social platform name. |
| `results.channel_id` | The unique YouTube channel identifier starting with UC. |
| `results.display_name` | The public display name of the channel. |
| `results.follower_count` | The aggregate number of subscribers associated with the channel. |
| `results.follower_count_estimated` | A boolean indicating whether the reported follower count is an estimate. |
| `results.precision` | The degree of accuracy for the reported subscriber count. |
| `results.url` | The full web URL for the channel page. |
| `results.username` | The handle of the channel without the leading symbol. |

### Notes

- Accepts channel handles with or without a leading @, full channel URLs, or channel IDs starting with UC.
- Returns aggregate subscriber totals rather than individual user lists.
- Fields such as following_count, post_count, like_count, and connection_count may be absent from the output.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/followers.json`](../../../catalog/models/youtube/followers.json) · Store page: https://www.sandbase.ai/model/youtube/followers
