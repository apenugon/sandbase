# Telegram Group Members API: pricing, parameters and code examples

`telegram/members` · data API · Telegram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/telegram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=telegram%2Fmembers#inspect)

**Price:** $0.001–$0.05 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List visible members of a public Telegram group using its username or link.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=100 | 0.001 |
| limit=5000 | 0.05 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(5000.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fmembers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fmembers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "telegram/members", "username": "DatascienceChats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('telegram/members', {'username': 'DatascienceChats'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("telegram/members", {
  "username": "DatascienceChats"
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
	result, err := c.Run(ctx, "telegram/members", sandbase.Params{
		"username": "DatascienceChats",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/telegram/members` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 5000 (default 100). Billed per block of 100 rows. default `100`; range 1–5000 |
| `username` | string | yes | Specifies the target public channel or group using formats such as name, @name, t.me/name, or t.me/s/name. Used by channel_posts and profile for public channels, group for public entity metadata, and members to…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns visible members from a public Telegram group or channel. It takes a group username or URL along with optional pagination and limit parameters. The output includes user identifiers, display names, profile handles, and last active status.

### Use cases

- Inspect member lists and participant profiles in public Telegram communities.
- Identify active members based on last-seen activity timestamps.
- Extract public usernames and profile URLs for research and analysis.
- Monitor roster changes and member turnover in public groups over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/telegram/members" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "DatascienceChats"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the target public channel or group using formats such as name, @name, t.me/name, or t.me/s/name. Used by channel_posts and profile for public channels, group for public entity metadata, and members to retrieve visible group members; private invite links are not supported, and complete member lists are not guaranteed. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 5000 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "members",
  "count": 8,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "telegram",
  "results": [
    {
      "id": "7413168036",
      "last_seen_at": "2026-12-27T13:58:06+00:00",
      "name": "Vijay",
      "platform": "telegram",
      "type": "user",
      "url": "https://t.me/Vijay86599",
      "username": "Vijay86599"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of member records returned in the current page. |
| `next_page_token` | Pagination token to provide in the subsequent request, or null if no further pages exist. |
| `pagination.has_more` | Indicates whether additional members are available to fetch. |
| `pagination.stop_reason` | Reason why the results stopped, such as reaching the end of the list. |
| `results[].id` | Unique numeric Telegram user identifier. |
| `results[].name` | Full display name set on the user profile. |
| `results[].username` | Telegram username handle without the leading @ symbol. |
| `results[].last_seen_at` | Timestamp or relative description of the user's most recent activity. |
| `results[].url` | Direct URL to the user's Telegram profile. |

### Notes

- Accepts username inputs formatted as name, @name, t.me/name, or t.me/s/name.
- Private group invite links are not supported, and full member lists are not guaranteed.
- Pass next_page_token into page_token for subsequent requests; tokens remain valid for 24 hours.
- The limit parameter accepts values from 1 to 5000, defaulting to 100.

### Pricing

$0.001 per block of 100 rows: the default 100 rows cost $0.001, up to 5000 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/telegram/members.json`](../../../catalog/models/telegram/members.json) · Store page: https://www.sandbase.ai/model/telegram/members
