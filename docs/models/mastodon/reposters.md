# Mastodon Post Rebloggers API: pricing, parameters and code examples

`mastodon/reposters` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Freposters#inspect)

**Price:** $0.005 per run in this example (actual price may vary) · **Modes:** sync

List Mastodon accounts that boosted or reblogged a specific post using its ID or direct link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Freposters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Freposters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/reposters", "post_id": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/reposters', {'post_id': '117711464952153091'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/reposters", {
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
	result, err := c.Run(ctx, "mastodon/reposters", sandbase.Params{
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

Same call via the path form: `POST /v1/api/mastodon/reposters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no…  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns profile details for accounts that boosted or reblogged a specific Mastodon post. Queries require either a full post link or a numeric post ID paired with the instance domain. Responses return up to 20 accounts per call.

### Use cases

- Analyze the audience amplifying an announcement or discussion thread.
- Track engagement and sharing patterns across federated instances.
- Identify influential accounts that shared a specific status.
- Collect profile statistics for users sharing topic-specific content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/reposters" \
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
  "action": "reposters",
  "count": 20,
  "next_page_token": "pt1.tDXUtNWmP9Z5v1nC6jXYEY8VMQ498dTR3luUDjWbBJ7ABCU0Si68f2wgS0OWpBaApMr5zyoMqrMwo8aTFXY_K-qBFnFtlo1bdYE-bkcVBAntMKe3RfC3fF5Gp1BPf30HwxAoBkCU8eai7Wh8wHtfGwWlF...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/accounts/avatars/115/946/346/685/883/365/original/d6261aeeeadc4188.png",
      "banner_url": "https://files.mastodon.social/accounts/headers/115/946/346/685/883/365/original/95466cc6fb29ebd4.jpg",
      "bio": "Just a one guy out of 5 milion that lives in Slovakia.\n\n#RustLang programmer and a constant #NixOS configurator.\n\nMay have subpar English and unpopular opini...",
      "created_at": "2026-01-23T00:00:00+00:00",
      "display_name": "Matúš",
      "follower_count": 33,
      "following_count": 44,
      "handle": "@dasmatus@mastodon.social",
      "id": "115946346685883365",
      "instance": "mastodon.social",
      "is_bot": false,
      "is_discoverable": true,
      "is_locked": false,
      "last_post_at": "2026-12-26T00:00:00+00:00",
      "platform": "mastodon",
      "post_count": 213,
      "profile_fields": [
        {
          "name": "My blog",
          "value": "https://dasmat.us"
        }
      ],
      "url": "https://mastodon.social/@dasmatus",
      "username": "dasmatus"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of reblogging accounts returned in the current response page. |
| `next_page_token` | Opaque pagination token required to request the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of accounts exist. |
| `results[].id` | Unique account identifier on the specified instance. |
| `results[].handle` | Full federated handle of the user including their home server. |
| `results[].follower_count` | Total number of accounts following this user. |
| `results[].following_count` | Total number of accounts this user follows. |
| `results[].post_count` | Total number of statuses posted by this account. |
| `results[].url` | Web address of the account's profile page. |

### Notes

- Pass a full post link to query without specifying an instance, or provide a numeric post ID along with its originating instance domain.
- Responses return up to 20 accounts per call; supply next_page_token as page_token in subsequent calls to fetch later pages.
- The final page omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.005 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/reposters.json`](../../../catalog/models/mastodon/reposters.json) · Store page: https://www.sandbase.ai/model/mastodon/reposters
