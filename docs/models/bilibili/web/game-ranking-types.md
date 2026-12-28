# Bilibili Game Ranking Types API: pricing, parameters and code examples

`bilibili/web/game-ranking-types` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-ranking-types#inspect)

**Price:** $0.001 per call · **Modes:** sync

List current game ranking categories and their corresponding identifier codes without requiring any request parameters.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-ranking-types#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-ranking-types#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-ranking-types"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-ranking-types', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-ranking-types", {});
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
	result, err := c.Run(ctx, "bilibili/web/game-ranking-types", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-ranking-types` with the body above minus `model`.

## Details

This endpoint returns the active game leaderboard categories on Bilibili, including charts for popularity, pre-registrations, and new titles. Each entry provides the ranking name and its associated numeric identifier. No input arguments are needed to query the list.

### Use cases

- Discover valid rank type IDs to query specific Bilibili game leaderboards.
- Display available game chart categories within an external gaming directory.
- Map leaderboard category identifiers to human-readable names for analytics.
- Track changes or additions to Bilibili's official game ranking classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-ranking-types" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": [
    {
      "rank_name": "热度榜",
      "rank_type": 1
    }
  ],
  "message": "成功",
  "request_id": "55372e51ceb54e8cbb1fc419e0aa849b",
  "ts": 1798346884741
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | Status code indicating whether the call succeeded, where 0 represents success. |
| `data[]` | List of available game ranking categories. |
| `data[].rank_name` | Display name of the game ranking category. |
| `data[].rank_type` | Unique numeric identifier for the ranking type. |
| `message` | Status or error message returned by the server. |
| `request_id` | Unique tracking string generated for the response. |
| `ts` | Server response timestamp in Unix epoch milliseconds. |

### Notes

- Requires an empty JSON object with no input parameters.
- A response code of 0 indicates a successful call.
- Numeric rank_type identifiers can be used as inputs in downstream leaderboard endpoints.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-ranking-types.json`](../../../../catalog/models/bilibili/web/game-ranking-types.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-ranking-types
