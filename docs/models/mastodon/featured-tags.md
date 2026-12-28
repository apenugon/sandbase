# Mastodon Profile Featured Hashtags API: pricing, parameters and code examples

`mastodon/featured-tags` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ffeatured-tags#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the featured hashtags pinned to a Mastodon user profile along with post counts for each tag. Provide a username, handle, or profile URL to view an account's featured topics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffeatured-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffeatured-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/featured-tags", "username": "Gargron"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/featured-tags', {'username': 'Gargron'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/featured-tags", {
  "username": "Gargron"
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
	result, err := c.Run(ctx, "mastodon/featured-tags", sandbase.Params{
		"username": "Gargron",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/featured-tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `instance` | string |  | Mastodon server to ask, such as mastodon.social; by default the server in username, or mastodon.social.  |
| `username` | string | yes | Account name, name or name@server, or the profile link.  |

## Details

This endpoint retrieves the hashtags that a Mastodon account highlights on its profile page. Each tag entry includes its total post count, display rank, and timestamp of the most recent post. You must provide an account identifier, with optional parameters to specify the instance domain and trim the result count.

### Use cases

- Identify the primary topics an account focuses on based on pinned hashtags.
- Track post frequency and activity dates across an account's featured tags.
- Audit a public profile to verify active topic links and tags.
- Compare tagged topic usage and post volumes across different accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/featured-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "Gargron"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Account name, name or name@server, or the profile link. |
| `instance` | string | No | Mastodon server to ask, such as mastodon.social; by default the server in username, or mastodon.social. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "featured_tags",
  "count": 4,
  "platform": "mastodon",
  "results": [
    {
      "id": "631443",
      "instance": "mastodon.social",
      "last_post_at": "2026-12-19T00:00:00+00:00",
      "name": "nowplaying",
      "platform": "mastodon",
      "post_count": 70,
      "rank": 1,
      "url": "https://mastodon.social/@Gargron/tagged/nowplaying"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of featured hashtags returned in the response. |
| `results[].id` | The unique identifier of the featured tag entry. |
| `results[].instance` | The Mastodon server domain hosting the account. |
| `results[].last_post_at` | The timestamp of the most recent post using this hashtag by the account. |
| `results[].name` | The text of the hashtag without the leading hash symbol. |
| `results[].post_count` | The total number of posts the account has made with this hashtag. |
| `results[].rank` | The order position of the hashtag on the user's profile. |
| `results[].url` | The direct web link to the account's filtered timeline for this hashtag. |

### Notes

- The username parameter accepts a plain username, a user@server format, or a complete profile link.
- Most Mastodon accounts do not feature tags on their profiles, which returns an empty results array.
- Setting the limit parameter restricts the response to at most that number of items.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/featured-tags.json`](../../../catalog/models/mastodon/featured-tags.json) · Store page: https://www.sandbase.ai/model/mastodon/featured-tags
