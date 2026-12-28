# Snapchat Public Stories API: pricing, parameters and code examples

`snapchat/stories` · data API · Snapchat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/snapchat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=snapchat%2Fstories#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve currently active public stories for a given Snapchat creator using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fstories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fstories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/stories", "username": "nba"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('snapchat/stories', {'username': 'nba'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("snapchat/stories", {
  "username": "nba"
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
	result, err := c.Run(ctx, "snapchat/stories", sandbase.Params{
		"username": "nba",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/snapchat/stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `username` | string | yes | Specifies a public creator handle, accepted as a plain username (with optional @ prefix) or a full snapchat.com profile URL. This parameter retrieves public profile data for profile, current public stories for stories,…  |

## Details

This endpoint delivers all active public snaps for a specified Snapchat account. It focuses strictly on snaps currently live on a user's public story and excludes saved profile highlights or private posts. Pass a creator handle or full profile link to access media links, author details, and posting timestamps.

### Use cases

- Monitor live snaps from brand accounts during active marketing campaigns.
- Collect real-time media links and timestamps for social media listening tools.
- Track active creator announcements across public Snapchat profiles.
- Archive ephemeral story media links before the snaps expire.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/snapchat/stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nba"}'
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
  "action": "stories",
  "count": 8,
  "platform": "snapchat",
  "results": [
    {
      "author_name": "NBA",
      "author_url": "https://www.snapchat.com/@nba",
      "id": "2wzhbo4SSiWIG-fd9lWR2wAAgaHNmandwa3N0AaKzZgF_AaKzZgBBAAAAAA",
      "media_url": "https://cf-st.sc-cdn.net/d/84zgXNyesrssAhn8E7zVj.1023.IRZXSOY?mo=GmoaDjICBH5IAlBLYAFoDXABUGBaEVBvcHVsYXJJbWFnZVN0b3J5ogEUCP8HIg8KAmgNEgAqB0lSWlhTT1miARQI5wci...",
      "platform": "snapchat",
      "posted_at": "2026-12-26T17:28:56+00:00",
      "username": "nba"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of operation performed by the endpoint. |
| `count` | The total number of story items returned in the results list. |
| `results[].author_name` | The display name of the account that posted the story. |
| `results[].author_url` | The web URL pointing to the creator's public profile. |
| `results[].id` | The unique identifier of the individual snap. |
| `results[].media_url` | The direct content URL for the story image or video. |
| `results[].posted_at` | The timestamp when the snap was posted, formatted in ISO 8601. |
| `results[].username` | The public handle of the account. |

### Notes

- The username input accepts a plain handle, a handle with a leading @ symbol, or a complete snapchat.com profile URL.
- Only public stories live at the time of the request are returned; saved profile highlights and friends-only stories are not accessible.
- Setting the limit parameter caps the returned array size but does not fetch additional older items.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/snapchat/stories.json`](../../../catalog/models/snapchat/stories.json) · Store page: https://www.sandbase.ai/model/snapchat/stories
