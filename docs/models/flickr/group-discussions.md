# Flickr Group Discussion Posts API: pricing, parameters and code examples

`flickr/group-discussions` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fgroup-discussions#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List recent discussion posts from a specified Flickr group using its group NSID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fgroup-discussions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fgroup-discussions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/group-discussions", "group_id": "34427469792@N01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/group-discussions', {'group_id': '34427469792@N01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/group-discussions", {
  "group_id": "34427469792@N01"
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
	result, err := c.Run(ctx, "flickr/group-discussions", sandbase.Params{
		"group_id": "34427469792@N01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/group-discussions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `group_id` | string | yes | The group's NSID, such as 34427469792@N01, not its short name.  |

## Details

Retrieve up to 20 of the newest discussion entries from a Flickr group forum. The query requires a valid group NSID and accepts an optional limit to cap the number of returned items. Each result includes the post title, author name, timestamp, message excerpt, and link.

### Use cases

- Monitor active community conversations and feedback in specialized photography groups.
- Track customer sentiment and questions across official platform support forums.
- Extract community topics to identify trending camera gear and techniques.
- Archive public group conversations for external moderation or research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/group-discussions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_id": "34427469792@N01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_id` | string | Yes | The group's NSID, such as 34427469792@N01, not its short name. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group_discussions",
  "count": 10,
  "platform": "flickr",
  "results": [
    {
      "author_name": "mag3737",
      "group_id": "34427469792@N01",
      "id": "tag:flickr.com,2004:/groupcomment/72157721926082064",
      "platform": "flickr",
      "posted_at": "2026-12-25T17:59:32+00:00",
      "text": "\"I uploaded more photos from my phone than I did with my camera, and now Flickr thinks I uploaded more photos from my phone than I did with my camera.\" Got it.",
      "title": "Reply to MY FLICKR YEAR is really rubbish... kudos to the marketing team.",
      "url": "https://www.flickr.com/groups/central/discuss/72157721926066050/72157721926082064/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of discussion posts returned in the response. |
| `results[]` | The list of recent discussion posts from the group. |
| `results[].author_name` | The screen name of the user who posted the comment or topic. |
| `results[].group_id` | The unique NSID of the group hosting the discussion. |
| `results[].id` | The unique identifier tag for the specific group comment. |
| `results[].posted_at` | The date and time when the message was posted, formatted in ISO 8601. |
| `results[].text` | The opening text excerpt of the discussion post. |
| `results[].title` | The subject line or thread title for the post. |
| `results[].url` | The direct web URL leading to the post on Flickr. |

### Notes

- The group_id parameter requires the group's full NSID format (such as 34427469792@N01), not its custom web name.
- A single query returns at most 20 of the newest posts across the group's discussions.
- Setting the limit parameter reduces the number of returned posts to the requested count, but does not fetch older history.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/group-discussions.json`](../../../catalog/models/flickr/group-discussions.json) · Store page: https://www.sandbase.ai/model/flickr/group-discussions
