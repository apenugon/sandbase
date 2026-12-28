# Xiaohongshu Pugongying Creator Note List API: pricing, parameters and code examples

`xiaohongshu/pgy-v2/data-v2-notes-detail` · data API · Xiaohongshu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/xiaohongshu.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xiaohongshu%2Fpgy-v2%2Fdata-v2-notes-detail#inspect)

**Price:** $0.021429 per call · **Modes:** sync

Get a paginated Xiaohongshu Pugongying creator note list with advertisement, sort-order, note-type, and third-platform filters. Use it to browse selected content from a known creator.

## Pricing

- **$0.021429 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Fpgy-v2%2Fdata-v2-notes-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Fpgy-v2%2Fdata-v2-notes-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaohongshu/pgy-v2/data-v2-notes-detail", "userId": "64b898310000000014037b21"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xiaohongshu/pgy-v2/data-v2-notes-detail', {'userId': '64b898310000000014037b21'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xiaohongshu/pgy-v2/data-v2-notes-detail", {
  "userId": "64b898310000000014037b21"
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
	result, err := c.Run(ctx, "xiaohongshu/pgy-v2/data-v2-notes-detail", sandbase.Params{
		"userId": "64b898310000000014037b21",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xiaohongshu/pgy-v2/data-v2-notes-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `userId` | string | yes | KOL's user ID.  |
| `noteType` | string |  | Type of note. one of: `ALL`, `COOPERATION`, `PHOTO_TEXT`, `VIDEO`; default `"ALL"` |
| `orderType` | string |  | Sorting order. one of: `LATEST`, `MOST_READ`, `MOST_INTERACT`; default `"LATEST"` |
| `pageNumber` | integer |  | Page number. default `1` |
| `advertiseSwitch` | string |  | Advertisement filter. one of: `ALL`, `ORGANIC_ONLY`; default `"ALL"` |
| `isThirdPlatform` | string |  | Whether from third-party platform. one of: `NO`, `YES`; default `"NO"` |

## Details

Get a paginated Xiaohongshu Pugongying creator note list with advertisement, sort-order, note-type, and third-platform filters. Use it to browse selected content from a known creator.

The response is the platform's original data structure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xiaohongshu/pgy-v2/data-v2-notes-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"userId": "64b898310000000014037b21"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `userId` | string | Yes | KOL's user ID. |
| `advertiseSwitch` | string | No | Advertisement filter. |
| `orderType` | string | No | Sorting order. |
| `noteType` | string | No | Type of note. |
| `isThirdPlatform` | string | No | Whether from third-party platform. |
| `pageNumber` | integer | No | Page number. |

### Pricing

Flat price per call. Failed calls and empty results are not charged.

---
Machine-readable: [`catalog/models/xiaohongshu/pgy-v2/data-v2-notes-detail.json`](../../../../catalog/models/xiaohongshu/pgy-v2/data-v2-notes-detail.json) · Store page: https://www.sandbase.ai/model/xiaohongshu/pgy-v2/data-v2-notes-detail
