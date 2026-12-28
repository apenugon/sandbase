# Epic Games Store Browse Discounted Games API: pricing, parameters and code examples

`epic-games/browse-discounted-games` · data API · Epic Games Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/epic-games-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=epic-games%2Fbrowse-discounted-games#inspect)

**Price:** $0.03 per call · **Modes:** sync

Browses the Epic Games Store catalog filtered to discounted games only (priceTier=tierDiscounted). Supports the same filtering, sorting, and pagination as browse_games. Returns paginated results with total count. Uses offset-based pagination via start parameter.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=epic-games%2Fbrowse-discounted-games#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=epic-games%2Fbrowse-discounted-games#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "epic-games/browse-discounted-games", "tag": "", "count": 5, "start": 0, "sort_by": "releaseDate", "category": "games/edition/base", "sort_dir": "ASC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('epic-games/browse-discounted-games', {'tag': '', 'count': 5, 'start': 0, 'sort_by': 'releaseDate', 'category': 'games/edition/base', 'sort_dir': 'ASC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("epic-games/browse-discounted-games", {
  "tag": "",
  "count": 5,
  "start": 0,
  "sort_by": "releaseDate",
  "category": "games/edition/base",
  "sort_dir": "ASC"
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
	result, err := c.Run(ctx, "epic-games/browse-discounted-games", sandbase.Params{
		"tag": "",
		"count": 5,
		"start": 0,
		"sort_by": "releaseDate",
		"category": "games/edition/base",
		"sort_dir": "ASC",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/epic-games/browse-discounted-games` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Genre or tag filter identifier used by the Epic Games Store API. Omitting returns all discounted games.  |
| `count` | integer |  | Number of items to return per page. default `40` |
| `start` | integer |  | Pagination offset (0-based). default `0` |
| `sort_by` | string |  | Sort field. default `"releaseDate"` |
| `category` | string |  | Category filter path. Common values: 'games/edition/base', 'Game', 'Apps'. one of: `games/edition/base`, `Game`, `Apps`; default `"games/edition/base"` |
| `sort_dir` | string |  | Sort direction. default `"DESC"` |

## Details

Browses the Epic Games Store catalog filtered to discounted games only (priceTier=tierDiscounted). Supports the same filtering, sorting, and pagination as browse_games. Returns paginated results with total count. Uses offset-based pagination via start parameter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "epic-games/browse-discounted-games", "tag": "", "count": 5, "start": 0, "sort_by": "releaseDate", "category": "games/edition/base", "sort_dir": "ASC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category filter path. Common values: 'games/edition/base', 'Game', 'Apps'. One of: `games/edition/base`, `Game`, `Apps`. |
| `count` | integer | No | Number of items to return per page. |
| `sort_by` | string | No | Sort field. |
| `sort_dir` | string | No | Sort direction. |
| `start` | integer | No | Pagination offset (0-based). |
| `tag` | string | No | Genre or tag filter identifier used by the Epic Games Store API. Omitting returns all discounted games. |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/epic-games/browse-discounted-games.json`](../../../catalog/models/epic-games/browse-discounted-games.json) · Store page: https://www.sandbase.ai/model/epic-games/browse-discounted-games
