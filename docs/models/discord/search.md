# Discord Server Search API: pricing, parameters and code examples

`discord/search` · data API · Discord · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discord.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discord%2Fsearch#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search public Discord servers by keyword to retrieve server details, member counts, online activity levels, and directory links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/search", "keyword": "game development"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discord/search', {'keyword': 'game development'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discord/search", {
  "keyword": "game development"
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
	result, err := c.Run(ctx, "discord/search", sandbase.Params{
		"keyword": "game development",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discord/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies search terms for public Discord server discovery in search or public user matching by username and display name in search_users. Does not index channel messages or grant access to private servers.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint finds discoverable Discord servers matching a specified keyword. Results include server names, descriptions, member counts, online counts, and icon URLs. Input requires a search term and supports pagination parameters to fetch additional pages.

### Use cases

- Discover public gaming communities relevant to specific game titles or genres.
- Track community size and active online membership for market research.
- Locate official development and support servers for software products.
- Collect public community links and server metadata for third-party directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discord/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "game development"}'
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
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.fydcUrbya8FcZ7A-WPA-0Jw4R7n4aymIvneFoMO2dcK-u-4Snu9MivlDhw9jEzVMMPOdUbY2yepoCjwflqYiMXeSGljhHb09eE3v4knMHpYm_ZmsCgUJXAT2syx6pkTg7wtV3jSY0Zq7_l-WawdaHnqx7...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "discord",
  "results": [
    {
      "banner_url": "https://cdn.discordapp.com/banners/1247414059909779578/d8c817a23c26e210e116bcf2997f86df.webp?size=480",
      "boost_count": 0,
      "directory_url": "https://discord.com/servers/coldd-game-development-1247414059909779578",
      "icon_url": "https://cdn.discordapp.com/icons/1247414059909779578/abce0e98cf6f8b845af3b6db174c3b23.png?size=256",
      "id": "1247414059909779578",
      "language": "en-US",
      "member_count": 10028,
      "name": "coldd | Game Development",
      "online_count": 1041,
      "platform": "discord",
      "text": "coldd is a leading development company focused on delivering the best pre-made assets for game developers to upgrade their game to their full potential, all ...",
      "url": "https://discord.com/servers/coldd-game-development-1247414059909779578",
      "vanity_url_code": "",
      "verification_level": "COMMUNITY, DISCOVERABLE"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the Discord server. |
| `results[].name` | Public name of the Discord server. |
| `results[].text` | Summary or description text provided for the server. |
| `results[].member_count` | Total number of members in the server. |
| `results[].online_count` | Number of server members currently online. |
| `results[].directory_url` | Web URL pointing to the server's public directory listing. |
| `results[].icon_url` | Direct URL to the server's icon image. |
| `results[].verification_level` | Discovery and community status flags assigned to the server. |
| `next_page_token` | Pagination token required to access the subsequent set of results. |

### Notes

- Search only indexes public, discoverable servers and does not access channel messages or private servers.
- The limit parameter controls the number of returned servers between 1 and 100, defaulting to 20.
- To paginate, provide the next_page_token from the previous response while keeping other parameters identical.
- Page tokens remain valid for 24 hours, and the final page contains no next_page_token.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discord/search.json`](../../../catalog/models/discord/search.json) · Store page: https://www.sandbase.ai/model/discord/search
