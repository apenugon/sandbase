# X / Twitter Trends API: pricing, parameters and code examples

`twitter/trends` · data API · X (Twitter) · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/x-twitter.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Ftrends#inspect)

**Price:** about $0.0001 per call · **Modes:** sync

Get current X (Twitter) trends for worldwide, a country, or a city in X ranking order, including the resolved location.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0001**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Ftrends#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Ftrends#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/trends", "limit": 10, "location": "US"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/trends', {'limit': 10, 'location': 'US'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/trends", {
  "limit": 10,
  "location": "US"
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
	result, err := c.Run(ctx, "twitter/trends", sandbase.Params{
		"limit": 10,
		"location": "US",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/trends` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Maximum number of ranked trends to return (1-50, default 50). default `50`; range 1–50 |
| `location` | string |  | Country name, city name, or ISO country code. Omit for worldwide trends.  |
| `requireFields` | array |  | Optional; omit it and routing is unchanged, with the cheapest source serving. Name the output fields this request must be able to return, for example `promoted`, and it is served only by a source that returns every one…  |

## Details

Returns the current ranked list of trending topics on X (Twitter) for worldwide, a country, or a city. It takes an optional `location` (country name, city name, or ISO country code) and an optional `limit`. The response also names the location it resolved.

### Use cases

- Show the top trending topics in the US on a news or social dashboard.
- Track when a topic enters or leaves the top 10 for a country by polling and comparing `rank`.
- Link each trend to its X search page with the `url` field.
- Compare what trends in one city against the whole country.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/trends" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 10, "location": "US"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Maximum number of ranked trends to return (1-50, default 50). |
| `location` | string | No | Country name, city name, or ISO country code. Omit for worldwide trends. |
| `requireFields` | array | No | Optional; omit it and routing is unchanged, with the cheapest source serving. Name the output fields this request must be able to return, for example `promoted`, and it is served only by a source that returns every one o |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "asOfUtc": 1793691889,
    "items": [
      {
        "name": "Bears",
        "query": "Bears",
        "rank": 1,
        "url": "http://twitter.com/search?q=Bears"
      }
    ],
    "location": "United States",
    "locationId": "23424977"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.items[].name` | Display name of the trend, such as `Bears`. |
| `data.items[].query` | Search query for the trend. Use it as the search text in a search call. |
| `data.items[].rank` | Position of the trend in X ranking order. `1` is the top trend. |
| `data.items[].url` | Link to the X search page for the trend. |
| `data.location` | Name of the location the API resolved from your `location` input, such as `United States`. |
| `data.locationId` | ID of the resolved location, as a string. In this response it is `23424977`. |
| `data.asOfUtc` | Time of the trend snapshot. The value looks like a Unix timestamp in seconds. |
| `found` | `true` when the lookup returned a result. A lookup that finds nothing returns `false`. |

### Notes

- Omit `location` to get worldwide trends.
- Set `limit` between 1 and 50. The default is 50.
- Use `requireFields` with `isHashtag` or `promoted` only if you need those fields. This can change which source serves the call and its price.
- To read the posts behind a trend, pass its `query` value to [Twitter Search Timeline](/apis/twitter/search).

### Pricing

Billed at the actual cost of each call, about $0.0001 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/trends.json`](../../../catalog/models/twitter/trends.json) · Store page: https://www.sandbase.ai/model/twitter/trends
