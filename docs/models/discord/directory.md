# Discord Server Directory API: pricing, parameters and code examples

`discord/directory` · data API · Discord · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discord.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discord%2Fdirectory#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List discoverable public Discord servers filtered by category presets. Accepts an optional category filter, result limit, and pagination token.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fdirectory#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fdirectory#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/directory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discord/directory', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discord/directory", {});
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
	result, err := c.Run(ctx, "discord/directory", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discord/directory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `category` | string |  | Filters server discovery in directory using preset values: gaming, entertainment, education, music, or science-and-tech. Leaving this unassigned returns unfiltered directory results; unrecognized categories are ignored.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

Retrieve discoverable public Discord servers along with member counts, active user counts, descriptions, and verification levels. Callers can filter listings by predefined topics like gaming or education, or leave the category empty to retrieve general listings. Results support pagination using tokens returned in each response.

### Use cases

- Track community size and active member counts across major public servers over time.
- Identify verified educational and technology servers for academic or community research.
- Populate discovery directories with popular entertainment and music communities.
- Compare active engagement ratios among top discoverable servers within a niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discord/directory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Filters server discovery in directory using preset values: gaming, entertainment, education, music, or science-and-tech. Leaving this unassigned returns unfiltered directory results; unrecognized categories are ignored. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "directory",
  "count": 20,
  "next_page_token": "pt1.9ZXJjWNqdmOubyF4kaRqyoO4n7wne-S3X348P29X-u29moDoS6i-C1LzQiR6gIRwkE1e2AQuE8sz7XNBS5hCQb8BssguzguddpSjZdv0cBtporVtFv_yRsVG91Nf8D0ANcwENxSrRe_8ZrBfa2ZQJ5Xlb...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "discord",
  "results": [
    {
      "banner_url": "https://cdn.discordapp.com/banners/302094807046684672/dbdf056b93bfa7a171f567c513ebf065.webp?size=480",
      "boost_count": 0,
      "directory_url": "https://discord.com/servers/minecraft-302094807046684672",
      "icon_url": "https://cdn.discordapp.com/icons/302094807046684672/609118c211aaf1a958503decd4e6e760.png?size=256",
      "id": "302094807046684672",
      "language": "en-US",
      "member_count": 4501727,
      "name": "MINECRAFT",
      "online_count": 412805,
      "platform": "discord",
      "text": "The official Minecraft Discord!",
      "url": "https://discord.com/servers/minecraft-302094807046684672",
      "vanity_url_code": "",
      "verification_level": "COMMUNITY, DISCOVERABLE, VERIFIED"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the Discord server. |
| `results[].name` | Display name of the server. |
| `results[].member_count` | Total count of registered members in the server. |
| `results[].online_count` | Number of server members currently online. |
| `results[].text` | Summary or description snippet explaining the server's focus. |
| `results[].verification_level` | Comma-separated status tags indicating community and verification attributes. |
| `results[].directory_url` | Web URL pointing to the server's public listing on Discord. |
| `next_page_token` | Token to pass into page_token on subsequent requests to retrieve the next page. |

### Notes

- Accepted values for category are gaming, entertainment, education, music, and science-and-tech; unrecognized values are ignored.
- Pass next_page_token directly into page_token with identical parameters to retrieve subsequent pages; tokens expire after 24 hours.
- The limit parameter controls row count per response from 1 to 100, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discord/directory.json`](../../../catalog/models/discord/directory.json) · Store page: https://www.sandbase.ai/model/discord/directory
