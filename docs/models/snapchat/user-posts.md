# Snapchat User Spotlight Posts API: pricing, parameters and code examples

`snapchat/user-posts` · data API · Snapchat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/snapchat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=snapchat%2Fuser-posts#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

List public Spotlight videos and clip metrics from a specified Snapchat creator profile. Provide a handle or profile URL to view video links, timestamps, and view counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/user-posts", "username": "fcbarcelona"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('snapchat/user-posts', {'username': 'fcbarcelona'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("snapchat/user-posts", {
  "username": "fcbarcelona"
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
	result, err := c.Run(ctx, "snapchat/user-posts", sandbase.Params{
		"username": "fcbarcelona",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/snapchat/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `username` | string | yes | Specifies a public creator handle, accepted as a plain username (with optional @ prefix) or a full snapchat.com profile URL. This parameter retrieves public profile data for profile, current public stories for stories,…  |

## Details

This endpoint returns public Spotlight short video posts from a designated creator account. Requests require a public username or profile link, with an optional limit parameter to cap the total returned items. Responses contain media URLs, thumbnail links, captions, and view counts.

### Use cases

- Analyze engagement metrics and view counts across a creator's Spotlight clips.
- Archive video media URLs and preview thumbnails from brand accounts.
- Monitor post frequency and text descriptions for competitive research.
- Ingest public Snapchat video data into social media analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/snapchat/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "fcbarcelona"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies a public creator handle, accepted as a plain username (with optional @ prefix) or a full snapchat.com profile URL. This parameter retrieves public profile data for profile, current public stories for stories, or Spotlight short videos for user_posts. Private chats and friends-only stories are not accessible. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 32,
  "platform": "snapchat",
  "results": [
    {
      "media_url": "https://bolt-gcdn.sc-cdn.net/bp/cbsY1zyMnZSdLMjVe30o4.27.IRZXSOY?mo=GmYaCzIBUUgCUC5gAWgNUKIBWhBTcG90bGlnaHRTaGFyaW5nogE8CBsSJwolCPv_xQEgATCcBDjAB0ABSg4KCVZFW...",
      "platform": "snapchat",
      "posted_at": "2026-12-23T09:23:13.393000+00:00",
      "text": "A group of FC Barcelona supporters gather in a hallway, sharing holiday cheer. They wear team-themed sweaters and festive accessories like tinsel necklaces a...",
      "thumbnail_url": "https://bolt-gcdn.sc-cdn.net/bp/cbsY1zyMnZSdLMjVe30o4.1400.IRZXSOY?mo=GkYaCTIBUUgCUC5gAVClAloQRGZMYXJnZVRodW1ibmFpbKIBEAj4CiILEgAqB0lSWlhTT1miARAIlgsiCxIAKgd...",
      "username": "fcbarcelona",
      "view_count": 44714
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier of the executed endpoint action. |
| `count` | Total number of items present in the results array. |
| `platform` | Name of the source platform. |
| `results[].media_url` | Direct URL pointing to the video media stream. |
| `results[].posted_at` | Timestamp indicating when the post appeared in ISO 8601 format. |
| `results[].text` | Text description or caption associated with the video. |
| `results[].thumbnail_url` | Direct URL pointing to the video preview image. |
| `results[].username` | Public handle of the post author. |
| `results[].view_count` | Number of views recorded for the video. |

### Notes

- Accepts a plain handle, an @-prefixed username, or a complete snapchat.com profile URL.
- Private accounts, private messages, and friends-only stories are not accessible.
- Setting the limit parameter restricts the output array to the requested number of items.
- Certain metadata keys such as duration, dimensions, and engagement counts may be omitted on some items.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/snapchat/user-posts.json`](../../../catalog/models/snapchat/user-posts.json) · Store page: https://www.sandbase.ai/model/snapchat/user-posts
