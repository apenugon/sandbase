# Google Maps Autocomplete API: pricing, parameters and code examples

`google-maps/autocomplete` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Fautocomplete#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get Google Maps search box suggestions for a partial query near a location, with place names, addresses and place IDs.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Fautocomplete#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Fautocomplete#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/autocomplete", "q": "coffee", "ll": "@30.2672,-97.7431,14z"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/autocomplete', {'q': 'coffee', 'll': '@30.2672,-97.7431,14z'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/autocomplete", {
  "q": "coffee",
  "ll": "@30.2672,-97.7431,14z"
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
	result, err := c.Run(ctx, "google-maps/autocomplete", sandbase.Params{
		"q": "coffee",
		"ll": "@30.2672,-97.7431,14z",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-maps/autocomplete` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the search query. A query that would be used to provide completion options.  |
| `cp` | string |  | Cursor pointer defines the position of cursor for the query provided, position starts from 0 which is a case where cursor is placed before the query `\|query`. If not provided acts as cursor is placed in the end of…  |
| `gl` | string |  | Parameter defines the country to use for the Google Maps Autocomplete search. It's a two-letter country code. (e.g., `us` for the United States, `uk` for United Kingdom, or `fr` for France) Head to the Google countries…  |
| `hl` | string |  | Parameter defines the language to use for the Google Maps Autocomplete search. It's a two or three-letter language code. (e.g., `en` for English, `es` for Spanish, or `fr` for French), optionally followed by a…  |
| `ll` | string | yes | Parameter defines the GPS coordinates of the location where you want the search to originate from. Its value must match the following format: `@` + `latitude` + `,` + `longitude` + `,` + `zoom/map_height` This will…  |
| `json_restrictor` | string |  | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details.  |

## Details

Get Google Maps search box suggestions for a partial query near a location, with place names, addresses and place IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-maps/autocomplete" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "coffee", "ll": "@30.2672,-97.7431,14z"}'
```

The result is returned in `outputs[0].data` as structured JSON.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the search query. A query that would be used to provide completion options. |
| `ll` | string | Yes | Parameter defines the GPS coordinates of the location where you want the search to originate from. Its value must match the following format: `@` + `latitude` + `,` + `longitude` + `,` + `zoom/map_height` This will form a string that looks  |
| `gl` | string | No | Parameter defines the country to use for the Google Maps Autocomplete search. It's a two-letter country code. (e.g., `us` for the United States, `uk` for United Kingdom, or `fr` for France) Head to the Google countries page for a full list  |
| `hl` | string | No | Parameter defines the language to use for the Google Maps Autocomplete search. It's a two or three-letter language code. (e.g., `en` for English, `es` for Spanish, or `fr` for French), optionally followed by a two-letter or three-digit regi |
| `cp` | string | No | Cursor pointer defines the position of cursor for the query provided, position starts from 0 which is a case where cursor is placed before the query `/query`. If not provided acts as cursor is placed in the end of query `query/`. |
| `json_restrictor` | string | No | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details. |

### Pricing

$0.010 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-maps/autocomplete.json`](../../../catalog/models/google-maps/autocomplete.json) · Store page: https://www.sandbase.ai/model/google-maps/autocomplete
