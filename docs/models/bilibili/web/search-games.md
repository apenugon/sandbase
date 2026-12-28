# Bilibili Game Search API: pricing, parameters and code examples

`bilibili/web/search-games` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fsearch-games#inspect)

**Price:** $0.001 per call · **Modes:** sync

Search for video games on Bilibili using text keywords. Returns matching game entries with IDs, titles, user ratings, and genre categories.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fsearch-games#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fsearch-games#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/search-games", "keyword": "原神"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/search-games', {'keyword': '原神'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/search-games", {
  "keyword": "原神"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/web/search-games", sandbase.Params{
		"keyword": "原神",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/search-games` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search keyword  |
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Items per page  |

## Details

This endpoint returns games indexed on Bilibili that match a query string. It accepts a search keyword alongside optional page number and page size parameters. Each record includes the game identifier, title variations, review scores, and category tags.

### Use cases

- Look up Bilibili game base IDs using title keywords.
- Retrieve Bilibili review scores and genre classifications for specific games.
- Obtain game icon image links for display in external libraries.
- Populate search suggestions for gaming tools and databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/search-games" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "原神"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search keyword |
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Items per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": [
    {
      "category": {
        "name": "角色扮演",
        "tag_id": "101484810399608196"
      },
      "expanded_name": "",
      "game_base_id": 105667,
      "game_name": "原神（PC版）",
      "game_name_v2": "原神（PC版）",
      "grade": 5.9,
      "icon": "//i0.hdslb.com/bfs/game/c94f11ebc80e85bac4cc5efcfb8354371d217641.png",
      "postfix_list": [],
      "source": 3,
      "website": ""
    }
  ],
  "message": "成功",
  "request_id": "b14bb97c7204422fa78ba1020b7c3ac3",
  "ts": 1798346882970
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].game_base_id` | Numeric identifier for the game entry. |
| `data[].game_name` | Primary name of the game. |
| `data[].grade` | User review score for the game. |
| `data[].category.name` | Genre or category classification name. |
| `data[].category.tag_id` | Identifier for the game category tag. |
| `data[].icon` | Relative URL path to the game icon image. |
| `data[].source` | Integer indicator representing the platform or distribution source. |

### Notes

- The page_num parameter uses one-based indexing.
- Keep the keyword and page_size values identical when querying subsequent pages.
- Image URLs provided in the icon field omit the protocol scheme and start with double slashes.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/search-games.json`](../../../../catalog/models/bilibili/web/search-games.json) · Store page: https://www.sandbase.ai/model/bilibili/web/search-games
