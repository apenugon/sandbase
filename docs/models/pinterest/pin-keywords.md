# Pinterest Pin Keywords API: pricing, parameters and code examples

`pinterest/pin-keywords` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fpin-keywords#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get keyword tags and search guide phrases linked to a specific Pinterest pin using its URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fpin-keywords#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fpin-keywords#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/pin-keywords", "url": "https://www.pinterest.com/pin/1115274295193526523/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/pin-keywords', {'url': 'https://www.pinterest.com/pin/1115274295193526523/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/pin-keywords", {
  "url": "https://www.pinterest.com/pin/1115274295193526523/"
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
	result, err := c.Run(ctx, "pinterest/pin-keywords", sandbase.Params{
		"url": "https://www.pinterest.com/pin/1115274295193526523/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/pin-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. e1_ IDs are not accepted; turn them into numeric IDs with resolve_pin.  |

## Details

This endpoint returns related keyword suggestions and search guide phrases associated with an individual Pinterest pin. It provides the position rank, keyword text, and generated search URL for each item. Queries require a numeric pin ID or a direct pin link containing the numeric identifier.

### Use cases

- Analyze topical keywords associated with top-ranking pins in a specific niche.
- Extract search suggestions to optimize text and descriptions for visual pins.
- Monitor keyword tags across competitor pins to detect category indexing patterns.
- Identify related search queries to expand organic discovery strategies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/pin-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/1115274295193526523/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. e1_ IDs are not accepted; turn them into numeric IDs with resolve_pin. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "pin_keywords",
  "count": 6,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:44+00:00",
      "keyword": "Tufted chair",
      "module_type": "GUIDE",
      "platform": "pinterest",
      "rank": 1,
      "search_url": "https://www.pinterest.com/search/pins/?source_module_id=OB_desc_undefined%253Atufted%2520chair_850eab88-6f50-497e-b975-63cf7e7c20ab&journey_depth=0&q=Tufted+..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of keyword tags returned for the pin. |
| `platform` | The source platform name. |
| `results[].collected_at` | The UTC timestamp indicating when the keyword information was retrieved. |
| `results[].keyword` | The suggested keyword phrase associated with the pin. |
| `results[].module_type` | The interface module classification for the tag, such as GUIDE. |
| `results[].rank` | The display order position of the keyword on the pin page. |
| `results[].search_url` | The Pinterest search URL corresponding to the keyword phrase. |

### Notes

- Accepts either a full pin URL containing a numeric ID or the numeric ID alone.
- Alphanumeric IDs starting with 'e1_' are not accepted and must be converted to numeric IDs before querying.
- Returns an empty list if Pinterest displays no search guide tags for the specified pin.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/pin-keywords.json`](../../../catalog/models/pinterest/pin-keywords.json) · Store page: https://www.sandbase.ai/model/pinterest/pin-keywords
