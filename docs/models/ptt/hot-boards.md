# PTT Busiest Boards API: pricing, parameters and code examples

`ptt/hot-boards` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fhot-boards#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List PTT boards with the highest current user activity, sorted by active online count. Filter results by category or keywords matching board names and titles.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=128 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(128.0, Math.max(1.0, (params.limit ?? 128) * 1.0)) / 128.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fhot-boards#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fhot-boards#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/hot-boards"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/hot-boards', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ptt/hot-boards", {});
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
	result, err := c.Run(ctx, "ptt/hot-boards", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ptt/hot-boards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 128 (default 128). Billed per block of 128 rows. default `128`; range 1–128 |
| `keyword` | string |  | Words in the post title, up to 100 characters, or one of PTT's operators: author:account, recommend:50, thread:title. In hot_boards it filters by board name or title.  |
| `category` | string |  | Keep one board category, as written in category_name.  |

## Details

This endpoint returns a ranked list of active PTT boards ordered by real-time online user count. It provides board identifiers, current board headlines, categories, and web URLs. Requests can optionally filter by category name, search keywords, and a maximum result limit up to 128.

### Use cases

- Identify trending community hubs and active topics across PTT in real time.
- Monitor traffic distribution and user engagement across specific board categories.
- Retrieve board identifiers required as inputs for board-specific post and comment endpoints.
- Track changes in active user counts across top discussion forums over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/hot-boards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Keep one board category, as written in category_name. |
| `keyword` | string | No | Words in the post title, up to 100 characters, or one of PTT's operators: author:account, recommend:50, thread:title. In hot_boards it filters by board name or title. |
| `limit` | integer | No | Rows to return, 1 to 128 (default 128). Billed per block of 128 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hot_boards",
  "count": 50,
  "platform": "ptt",
  "results": [
    {
      "category_name": "綜合",
      "id": "Gossiping",
      "is_hot": true,
      "name": "Gossiping",
      "online_count": 3599,
      "platform": "ptt",
      "rank": 1,
      "title": "[八翻] 聖誕夜單人用餐大亂鬥6.0看置底",
      "url": "https://www.ptt.cc/bbs/Gossiping/index.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of boards returned in the response. |
| `results[].rank` | The activity rank of the board based on current active users. |
| `results[].id` | The unique board identifier used in other platform endpoints. |
| `results[].name` | The standard name of the board. |
| `results[].category_name` | The category classification assigned to the board. |
| `results[].online_count` | The number of users currently active on the board. |
| `results[].title` | The current header or announcement title set for the board. |
| `results[].is_hot` | Indicates whether the board currently holds active trending status. |
| `results[].url` | The web URL pointing to the board index on PTT. |

### Notes

- The limit parameter accepts an integer between 1 and 128, defaulting to 128.
- The keyword parameter accepts text up to 100 characters and filters by board name or title.
- The category parameter must match the exact string format found in category_name.
- If no boards match the query filters, results contains an empty array and count is 0.

### Pricing

$0.0045 per block of 128 rows: the default 128 rows cost $0.0045, up to 128 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/hot-boards.json`](../../../catalog/models/ptt/hot-boards.json) · Store page: https://www.sandbase.ai/model/ptt/hot-boards
