# Google News Editions and Topics API: pricing, parameters and code examples

`google-news/editions` · data API · Google News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-news%2Feditions#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List supported country and language edition pairs alongside available topics for Google News.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Feditions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-news%2Feditions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/editions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-news/editions', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-news/editions", {});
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
	result, err := c.Run(ctx, "google-news/editions", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-news/editions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns all supported country and language edition combinations along with their associated topics. It requires no mandatory parameters, but accepts an optional limit to restrict the number of returned entries. The data provides configuration values for querying localized headlines and category feeds.

### Use cases

- Discover valid country codes and language identifiers to configure localized headline requests.
- Populate locale and country selection menus in a news reader interface.
- Check available topic categories for a specific country before querying category-based news feeds.
- Maintain a synchronized reference table of all active Google News regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-news/editions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "editions",
  "count": 49,
  "platform": "google_news",
  "results": [
    {
      "ceid": "US:en",
      "country_code": "US",
      "country_name": "United States",
      "language": "en-US",
      "platform": "google_news",
      "topics": [
        "world"
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier of the executed action. |
| `count` | Total count of edition entries returned in the results array. |
| `platform` | Target news platform identifier. |
| `results[].ceid` | Edition identifier combining the country code and language code. |
| `results[].country_code` | Two-letter country code for the edition. |
| `results[].country_name` | Full name of the country for the edition. |
| `results[].language` | Locale language tag used by the edition. |
| `results[].topics[]` | Topic categories supported by the edition. |

### Notes

- Omit the limit parameter to retrieve the entire list of available editions in one request.
- The limit parameter accepts positive integers (greater than or equal to 1) and only truncates the output array.
- This endpoint does not use pagination tokens or offsets.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-news/editions.json`](../../../catalog/models/google-news/editions.json) · Store page: https://www.sandbase.ai/model/google-news/editions
