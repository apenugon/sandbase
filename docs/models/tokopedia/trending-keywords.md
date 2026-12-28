# Tokopedia Trending Searches API: pricing, parameters and code examples

`tokopedia/trending-keywords` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Ftrending-keywords#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List current trending search terms on Tokopedia in rank order with associated search URLs and image links. Takes no required parameters, with an optional limit to cap the number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Ftrending-keywords#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Ftrending-keywords#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/trending-keywords"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/trending-keywords', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/trending-keywords", {});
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
	result, err := c.Run(ctx, "tokopedia/trending-keywords", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/trending-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns real-time trending search keywords from Tokopedia alongside their ranking order, promotional images, and direct search URLs. No request parameters are required to fetch the standard set of trending queries. An optional limit parameter can restrict the number of items in the response.

### Use cases

- Track rising consumer demand and popular product queries across the marketplace.
- Identify sudden breakout search terms to adjust e-commerce advertising strategies.
- Populate search suggestion widgets with live trending retail topics.
- Analyze popular product keywords to optimize inventory and catalog titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/trending-keywords" \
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
  "action": "trending_keywords",
  "count": 6,
  "platform": "tokopedia",
  "results": [
    {
      "collected_at": "2026-12-27T08:45:58+00:00",
      "image_url": "https://p16-uploadpedia-sg.tokopedia-static.net/tos-alisg-i-zxty12jeln-sg/13134fea-1aec-467f-a422-db1e4b17913e.png~tplv-zxty12jeln-origin-image.image",
      "keyword": "caplang 60 ml",
      "platform": "tokopedia",
      "rank": 1,
      "url": "https://www.tokopedia.com/search?navsource=home&q=caplang+60+ml&source=universe&st=product"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name identifying the type of data returned. |
| `count` | The total number of trending items returned in the response. |
| `platform` | The platform identifier for the data source. |
| `results[]` | List of trending search keyword records. |
| `results[].collected_at` | The ISO 8601 UTC timestamp recording when the data was retrieved. |
| `results[].image_url` | Direct URL to the icon or image paired with the trending keyword. |
| `results[].keyword` | The trending search phrase. |
| `results[].rank` | The rank position of the search keyword, starting from 1. |
| `results[].url` | Direct Tokopedia URL linking to product search results for the keyword. |

### Notes

- The request body can be left as an empty JSON object because there are no required parameters.
- The limit parameter accepts an integer of 1 or greater to trim the maximum number of items returned.
- The response typically contains about 6 active trending queries ordered from highest to lowest rank.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/trending-keywords.json`](../../../catalog/models/tokopedia/trending-keywords.json) · Store page: https://www.sandbase.ai/model/tokopedia/trending-keywords
