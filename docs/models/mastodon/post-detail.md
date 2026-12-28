# Mastodon Post Details API: pricing, parameters and code examples

`mastodon/post-detail` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get engagement metrics, text content, author data, and mentions for a specific Mastodon post using its ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/post-detail", "post_id": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/post-detail', {'post_id': '117711464952153091'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/post-detail", {
  "post_id": "117711464952153091"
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
	result, err := c.Run(ctx, "mastodon/post-detail", sandbase.Params{
		"post_id": "117711464952153091",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no…  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org.  |

## Details

Retrieve metrics, text content, author profile information, and interaction counts for an individual Mastodon status. Provide either the post's direct URL or its numeric ID along with the target server instance. The response returns engagement numbers including likes, replies, and boosts alongside metadata.

### Use cases

- Track engagement metrics such as like, boost, and reply counts for a target post.
- Extract text content and tagged accounts from posts for sentiment analysis.
- Monitor official announcements from specific Mastodon organizations.
- Archive public status updates including content flags, timestamps, and author profile details.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "117711464952153091"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance. |
| `instance` | string | No | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "mastodon",
  "results": {
    "author_avatar_url": "https://files.mastodon.social/accounts/avatars/000/013/179/original/b4ceb19c9c54ec7e.png",
    "author_id": "13179",
    "author_name": "Mastodon",
    "author_url": "https://mastodon.social/@Mastodon",
    "author_username": "Mastodon",
    "comment_count": 32,
    "hashtags": [],
    "id": "117711464952153091",
    "instance": "mastodon.social",
    "is_nsfw": false,
    "is_reblog": false,
    "is_reply": false,
    "language": "en",
    "like_count": 1186,
    "mentions": [
      {
        "acct": "EUCommission@ec.social-network.europa.eu",
        "id": "112451713680179619",
        "url": "https://ec.social-network.europa.eu/@EUCommission"
      }
    ],
    "platform": "mastodon",
    "posted_at": "2026-12-01T14:13:33+00:00",
    "quote_count": 17,
    "reblog_count": 1082,
    "text": "The @EUCommission has proposed the KIDS Act, a law meant to protect young people from harmful social media platforms. In practice it will fall short of that ...",
    "url": "https://mastodon.social/@Mastodon/117711464952153091",
    "visibility": "public"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique identifier of the post on the queried instance. |
| `results.text` | The main text body of the post. |
| `results.author_username` | The username of the account that authored the status. |
| `results.like_count` | The total number of favorites or likes received by the post. |
| `results.reblog_count` | The number of times users boosted or shared the post. |
| `results.comment_count` | The total count of replies received by the post. |
| `results.posted_at` | The timestamp indicating when the post appeared, formatted in ISO 8601. |
| `results.mentions[].acct` | The handle or account address of a mentioned user. |

### Notes

- Provide either a complete post URL or a numeric post ID as the post_id parameter.
- When supplying a numeric post ID, specify the instance domain if the post originated outside mastodon.social.
- Post IDs differ across individual Mastodon instances for the same federated post.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/post-detail.json`](../../../catalog/models/mastodon/post-detail.json) · Store page: https://www.sandbase.ai/model/mastodon/post-detail
