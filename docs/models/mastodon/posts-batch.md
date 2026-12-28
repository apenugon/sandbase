# Mastodon Posts by ID API: pricing, parameters and code examples

`mastodon/posts-batch` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fposts-batch#inspect)

**Price:** $0.005021 per run in this example (actual price may vary) · **Modes:** sync

Retrieve full post details, engagement statistics, and author information for up to 20 Mastodon post IDs from a specific server instance.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005021 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005021)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fposts-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fposts-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/posts-batch", "post_ids": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/posts-batch', {'post_ids': '117711464952153091'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/posts-batch", {
  "post_ids": "117711464952153091"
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
	result, err := c.Run(ctx, "mastodon/posts-batch", sandbase.Params{
		"post_ids": "117711464952153091",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/posts-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `instance` | string |  | Mastodon server the post IDs belong to, such as mastodon.social (default). IDs differ between servers.  |
| `post_ids` | string | yes | 1 to 20 numeric post IDs, as an array or separated by commas.  |

## Details

This endpoint returns post data including text content, author profiles, and interaction metrics such as likes and boosts. It requires 1 to 20 numeric post IDs and accepts an optional server instance domain. Results reflect the data stored on the designated Mastodon server.

### Use cases

- Retrieve current engagement statistics such as likes, replies, and reblogs for specific posts.
- Display embedded post content and author metadata in external dashboards.
- Audit stored post references to verify visibility status and content sensitivity flags.
- Extract mentioned accounts and hashtags from a selected set of statuses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/posts-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_ids": "117711464952153091"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_ids` | string | Yes | 1 to 20 numeric post IDs, as an array or separated by commas. |
| `instance` | string | No | Mastodon server the post IDs belong to, such as mastodon.social (default). IDs differ between servers. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "posts_batch",
  "count": 1,
  "platform": "mastodon",
  "results": [
    {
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
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of posts returned in the current response. |
| `results[].id` | The unique numeric identifier of the post on the queried instance. |
| `results[].author_username` | The username of the account that authored the post. |
| `results[].text` | The plain text body of the post. |
| `results[].like_count` | The total number of favorites or likes the post has received. |
| `results[].reblog_count` | The number of times the post has been reblogged or boosted. |
| `results[].comment_count` | The total number of direct replies to the post. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the post appeared. |
| `results[].mentions[].acct` | The username or federated account handle of a user tagged in the post. |

### Notes

- Accepts 1 to 20 post IDs as an array or as a comma-separated string.
- Post IDs are specific to each instance; the query defaults to mastodon.social if no instance is specified.
- The limit parameter caps the maximum count of returned results in the response.

### Pricing

$0.005021 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/posts-batch.json`](../../../catalog/models/mastodon/posts-batch.json) · Store page: https://www.sandbase.ai/model/mastodon/posts-batch
