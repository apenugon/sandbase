# Brave Rich Search API: pricing, parameters and code examples

`brave/web-rich` · data API · Brave · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/brave.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=brave%2Fweb-rich#inspect)

**Price:** $0.005 per call · **Modes:** sync

Rich Search from Brave. Returns the official Brave API response unchanged.

## Pricing

- **$0.005 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=brave%2Fweb-rich#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=brave%2Fweb-rich#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brave/web-rich", "callback_key": "9a186935547145e29271648369eeec01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('brave/web-rich', {'callback_key': '9a186935547145e29271648369eeec01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("brave/web-rich", {
  "callback_key": "9a186935547145e29271648369eeec01"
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
	result, err := c.Run(ctx, "brave/web-rich", sandbase.Params{
		"callback_key": "9a186935547145e29271648369eeec01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/brave/web-rich` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `callback_key` | string | yes | The callback key to use for the rich header  |

## Details

Returns the rich result data for a Brave web search. You pass a `callback_key` and get back a `type` and a `results` list.

### Use cases

- Fetch the rich result block (such as weather or other enhanced answers) that Brave flags in a web search response.
- Complete a two-step search flow by resolving the rich header from a web search into its full data.
- Check whether a given search produced any rich data by testing if `results` is empty.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/brave/web-rich" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"callback_key": "9a186935547145e29271648369eeec01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `callback_key` | string | Yes | The callback key to use for the rich header |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [],
  "type": "rich"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `type` | Response type. The value is `rich` for this API. |
| `results` | List of rich result items for the callback key. It is an empty list when Brave has no rich data for the key. |

### Notes

- Get `callback_key` from the rich header in the response of [Brave Web Search](/apis/brave/web). Send that value unchanged.
- The sample response has an empty `results` list, so a key can return no rich data.
- For other result types, see [Brave News Search](/apis/brave/news) or [Brave Image Search](/apis/brave/images).

### Pricing

$0.005 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/brave/web-rich.json`](../../../catalog/models/brave/web-rich.json) · Store page: https://www.sandbase.ai/model/brave/web-rich
