# Brave POI Descriptions API: pricing, parameters and code examples

`brave/local-descriptions` · data API · Brave · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/brave.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=brave%2Flocal-descriptions#inspect)

**Price:** $0.005 per call · **Modes:** sync

POI Descriptions from Brave. Returns the official Brave API response unchanged.

## Pricing

- **$0.005 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=brave%2Flocal-descriptions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=brave%2Flocal-descriptions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brave/local-descriptions", "ids": ["loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA="]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('brave/local-descriptions', {'ids': ['loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA=']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("brave/local-descriptions", {
  "ids": [
    "loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA="
  ]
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
	result, err := c.Run(ctx, "brave/local-descriptions", sandbase.Params{
		"ids": []any{"loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA="},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/brave/local-descriptions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | A list of unique identifiers for the location. The ids are valid only for 8 hours.  |

## Details

Returns a text description for each place ID you send. The input is a required `ids` array of location IDs, and each ID returns one description object.

### Use cases

- Add a short written summary to a map listing or place card for a cafe, shop or landmark.
- Fill a travel or local guide with place descriptions after a place search.
- Give an LLM background text about a business before it answers a question about that place.
- Show a description next to POI details such as address or opening hours.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/brave/local-descriptions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA="]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | array | Yes | A list of unique identifiers for the location. The ids are valid only for 8 hours. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "description": "**Storyville Coffee Pike Place** is a renowned specialty coffee roaster and café…",
      "id": "loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA=",
      "type": "local_description"
    }
  ],
  "type": "local_descriptions"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results` | List of description objects. It holds one entry for each ID you sent. |
| `results[].id` | The location ID this description belongs to. Use it to match each description to the ID in your request. |
| `results[].description` | Text description of the place. It can contain Markdown, such as `**bold**` around the place name. |
| `results[].type` | Type of the item. In this response it is `local_description`. |
| `type` | Type of the whole response. In this response it is `local_descriptions`. |

### Notes

- Get the location IDs from [Brave Place Search](/apis/brave/local-place-search) or [Brave Local POIs](/apis/brave/local-pois).
- The IDs are valid for only 8 hours, so request fresh IDs if a call fails with an old one.
- Location IDs look like `loc4DFZ5OEXSZVDUAEEDV6PMTFK6YDFANIHQIRRVKLA=`.
- Send several IDs in one `ids` array to get several descriptions in one call.

### Pricing

$0.005 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/brave/local-descriptions.json`](../../../catalog/models/brave/local-descriptions.json) · Store page: https://www.sandbase.ai/model/brave/local-descriptions
