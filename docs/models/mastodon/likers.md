# Mastodon Accounts That Favourited a Post API: pricing, parameters and code examples

`mastodon/likers` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Flikers#inspect)

**Price:** $0.005 per run in this example (actual price may vary) · **Modes:** sync

List accounts that favourited a specific Mastodon post using its numeric ID or public web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Flikers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Flikers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/likers", "post_id": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/likers', {'post_id': '117711464952153091'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/likers", {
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
	result, err := c.Run(ctx, "mastodon/likers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/mastodon/likers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no…  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves profiles of accounts that favourited a given Mastodon post, providing 20 accounts per page. Requests require either the full URL of the post or its numeric ID paired with the host instance domain. To cycle through results, supply the returned token into subsequent calls.

### Use cases

- Audit audience engagement on specific posts across federated servers.
- Identify community members interacting with announcement posts.
- Track user reach and interactions for social media performance reports.
- Collect profile details of users reacting to specific topics for demographic research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/likers" \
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
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "likers",
  "count": 20,
  "next_page_token": "pt1.leRHUPo5NedwxHyJidqePN_hC8hPpauM5ANGvXe7AYue0jB2pyLmJSTpGfx0hvMxeDA8Ovl8OXjc413v-gBah7U_kMTfybGY6_oydtuRHidQ25Bu-RJ-o7hE5h7gzntVgn0B4aGEz54PybLICytUBZTCg...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/cache/accounts/avatars/114/212/448/945/417/395/original/6bd6f23e79bea4bd.jpeg",
      "banner_url": "https://mastodon.social/headers/original/missing.png",
      "bio": "Interested in, among many other things, music making, photography, astronomy, software development and Linux.\n\nAnarchist, vegan, intersectionel feminist, dee...",
      "created_at": "2025-03-23T00:00:00+00:00",
      "display_name": "Marcus",
      "follower_count": 45,
      "following_count": 62,
      "handle": "@marcusxms@friendica.dk",
      "id": "114212448945417395",
      "instance": "friendica.dk",
      "is_bot": false,
      "is_discoverable": true,
      "is_locked": true,
      "last_post_at": "2026-12-25T00:00:00+00:00",
      "platform": "mastodon",
      "post_count": 537,
      "url": "https://friendica.dk/profile/marcusxms",
      "username": "marcusxms"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed to the next query to retrieve the following batch of results. |
| `pagination.has_more` | Boolean flag indicating whether additional accounts remain to be fetched. |
| `results[].id` | The unique account identifier on the target instance. |
| `results[].username` | The account's local username without the domain. |
| `results[].handle` | The full federated user handle, including instance domain. |
| `results[].display_name` | The public display name shown on the user's profile. |
| `results[].follower_count` | The number of accounts following this user. |
| `results[].following_count` | The number of accounts this user follows. |
| `results[].post_count` | The total number of posts shared by this account. |

### Notes

- Provide either a full post URL in post_id or supply a numeric ID alongside its specific instance domain.
- Each call returns up to 20 profiles; pass the previous next_page_token value into page_token to fetch the next page.
- The final page of results contains no next_page_token value.

### Pricing

$0.005 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/likers.json`](../../../catalog/models/mastodon/likers.json) · Store page: https://www.sandbase.ai/model/mastodon/likers
