# Lemmy Community Directory API: pricing, parameters and code examples

`lemmy/communities` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunities#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List communities discovered or hosted by a Lemmy instance with engagement statistics and metadata. Filter by scope and sort by activity levels, subscriber counts, or submission dates.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcommunities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcommunities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/communities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/communities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/communities", {});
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
	result, err := c.Run(ctx, "lemmy/communities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/communities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: active_users (default, most active this month first), subscribers, most_comments, hot, new or old.  |
| `scope` | string |  | all (default) for every community the server knows, or local for the ones hosted on it.  |
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns communities known to a specified Lemmy server, yielding 20 records per response. By default, it retrieves communities indexed by lemmy.zip sorted by monthly active users. Users can target specific instances, limit results to locally hosted communities, or choose alternate sort orders.

### Use cases

- Discover the most active discussion boards across federated Lemmy servers.
- Monitor subscriber and post growth metrics for specific community topics.
- Identify locally hosted communities on individual Lemmy instances.
- Catalog active federated groups for content curation or aggregation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/communities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read here; their content is also on lemmy.zip. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `scope` | string | No | all (default) for every community the server knows, or local for the ones hosted on it. |
| `sort` | string | No | Order: active_users (default, most active this month first), subscribers, most_comments, hot, new or old. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "communities",
  "count": 20,
  "next_page_token": "pt1.N1EE1zSY2xvjq9iIRjg_v-Ly8axCvBNdk7_oYoj2OBmd4FuNSb9NRrm5weQC76OVcYIjQC_IFFZ7XvA4lLwEgUY8Mwu9JnmTDw-eOjla1h1t_IiJ5aN8SY6b-BVMmWUnW1YcyQTs_LqpDiYp1hvWICQzV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "active_users_day": 4098,
      "active_users_month": 16349,
      "active_users_week": 9731,
      "banner_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.world%2Fpictrs%2Fimage%2F7f4a91de-49a1-4f76-a257-afab586d9abf.png",
      "comment_count": 774858,
      "created_at": "2023-06-10T16:30:55+00:00",
      "description": "Welcome to Lemmy Shitpost. Here you can shitpost to your hearts content.\n\nAnything and everything goes. Memes, Jokes, Vents and Banter. Though we still have ...",
      "icon_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.world%2Fpictrs%2Fimage%2F64bfcc49-c61e-44c8-9908-037f6bf61361.webp",
      "id": "221",
      "instance": "lemmy.zip",
      "is_nsfw": false,
      "is_posting_restricted": false,
      "name": "lemmyshitpost",
      "platform": "lemmy",
      "post_count": 33059,
      "subscriber_count": 44703,
      "title": "Lemmy Shitpost",
      "updated_at": "2025-12-12T23:31:44+00:00",
      "url": "https://lemmy.world/c/lemmyshitpost"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of community records returned in the current response. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of communities. |
| `pagination.has_more` | Indicates whether additional pages of communities are available. |
| `results[].id` | The unique numeric identifier of the community on the queried instance. |
| `results[].name` | The internal system handle or slug for the community. |
| `results[].title` | The display name of the community. |
| `results[].subscriber_count` | Total count of users subscribed to the community. |
| `results[].active_users_month` | Number of unique users active in the community over the past month. |
| `results[].post_count` | Total number of submissions in the community. |
| `results[].url` | The canonical web URL of the community. |

### Notes

- Set scope to 'local' to restrict results to communities hosted on the queried instance, or 'all' to include federated records.
- Pagination uses cursor tokens: pass next_page_token back as page_token without changing other parameters.
- The default instance is lemmy.zip; community IDs are specific to each server instance and differ across hosts.
- Responses return up to 20 community items per page.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/communities.json`](../../../catalog/models/lemmy/communities.json) · Store page: https://www.sandbase.ai/model/lemmy/communities
