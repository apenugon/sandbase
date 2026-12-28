# Discord User Search API: pricing, parameters and code examples

`discord/search-users` · data API · Discord · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discord.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discord%2Fsearch-users#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for public Discord accounts matching a query by username or display name. Returns matching user profiles, identifiers, avatars, and associated server counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fsearch-users#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fsearch-users#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/search-users", "keyword": "leo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discord/search-users', {'keyword': 'leo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discord/search-users", {
  "keyword": "leo"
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
	result, err := c.Run(ctx, "discord/search-users", sandbase.Params{
		"keyword": "leo",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discord/search-users` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies search terms for public Discord server discovery in search or public user matching by username and display name in search_users. Does not index channel messages or grant access to private servers.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves public Discord user profiles matching a search string across usernames and display names. It requires a keyword query and supports an optional result limit and pagination token. Each record includes account metadata such as user IDs, registration dates, display names, and public server counts.

### Use cases

- Locate public Discord accounts that match specific creator names or brand handles.
- Audit public user profiles across indexed servers for identity verification.
- Extract Discord user identifiers and profile avatars for cross-platform community directories.
- Monitor handle variations and potential impersonation attempts across public communities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discord/search-users" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "leo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search terms for public Discord server discovery in search or public user matching by username and display name in search_users. Does not index channel messages or grant access to private servers. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_users",
  "count": 20,
  "next_page_token": "pt1.up0p9bG4Dw3eQx7_JcsXRE0oV-_ZqsCeayP-vN3ChNqD8-pwqiD5qJHFnsqxQlKNwx0uf-7wM9X3wu8HMThM-c6cfpwNlnyb4sTCWLaEGl55ybejVEwEslLFMsV5HS6-0anydwQHHdhkkA0MMPP39pcFE...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "discord",
  "results": [
    {
      "avatar": "https://cdn.discordapp.com/avatars/1372015515136168023/415b7bf792734f5b2beb89bc17184197.webp?size=32",
      "created_at": "2025-05-14T00:00:00+00:00",
      "id": "1372015515136168023",
      "invite_count": 65,
      "name": "﹕ ꒰ა  Leo .ᐟ  ֹ   ₊",
      "platform": "discord",
      "server_count": 65,
      "username": "proxy.leo"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique Discord snowflake identifier for the user account. |
| `results[].username` | Discord account handle. |
| `results[].name` | Display name configured on the user profile. |
| `results[].avatar` | Direct URL to the user profile image hosted on Discord's content delivery network. |
| `results[].created_at` | Account registration timestamp formatted in ISO 8601 UTC. |
| `results[].server_count` | Total count of indexed public servers associated with the user. |
| `results[].invite_count` | Total count of public server invites associated with the user. |
| `next_page_token` | Cursor token used to fetch the subsequent page of results. |
| `pagination.has_more` | Boolean indicating whether more result pages are available. |

### Notes

- The keyword parameter matches against public usernames and display names; it does not search private servers or channel messages.
- Set the limit parameter between 1 and 100 to configure the number of records returned per response, with a default of 20.
- For pagination, pass next_page_token into page_token on the following request without altering other parameters; tokens expire after 24 hours.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discord/search-users.json`](../../../catalog/models/discord/search-users.json) · Store page: https://www.sandbase.ai/model/discord/search-users
