# Nextdoor Directory Listings API: pricing, parameters and code examples

`nextdoor/directory` · data API · Nextdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nextdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nextdoor%2Fdirectory#inspect)

**Price:** $0.002084–$0.004168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List public directory entries including neighborhoods and areas from a specified Nextdoor city or directory URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=25 | 0.002084 |
| limit=50 | 0.004168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 25) * 1.0)) / 25.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nextdoor%2Fdirectory#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nextdoor%2Fdirectory#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nextdoor/directory", "url": "https://nextdoor.com/city/san-francisco--ca/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nextdoor/directory', {'url': 'https://nextdoor.com/city/san-francisco--ca/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nextdoor/directory", {
  "url": "https://nextdoor.com/city/san-francisco--ca/"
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
	result, err := c.Run(ctx, "nextdoor/directory", sandbase.Params{
		"url": "https://nextdoor.com/city/san-francisco--ca/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nextdoor/directory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full URL of a public Nextdoor city, neighborhood, business, or directory page. The profile action parses local profile data from the page, while the directory action extracts public directory entries. It…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 25). Billed per block of 25 rows. default `25`; range 1–50 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves public directory records from Nextdoor city and directory pages. It requires a valid public page URL and accepts optional pagination settings. It only extracts public entries and does not access private feeds or personal member profiles.

### Use cases

- Compile an inventory of neighborhoods across a specific metropolitan area.
- Map out local boundaries and community names for geographic research.
- Collect target public neighborhood URLs for localized research and data aggregation.
- Track neighborhood additions and directory changes across target cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nextdoor/directory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://nextdoor.com/city/san-francisco--ca/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full URL of a public Nextdoor city, neighborhood, business, or directory page. The profile action parses local profile data from the page, while the directory action extracts public directory entries. It does not query personal user profiles or fetch private feeds requiring authentication. Neighborhood and business pages may expose only limited public data such as titles, descriptions, and photos. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 25). Billed per block of 25 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "directory",
  "count": 25,
  "next_page_token": "pt1.Ese2WPbmH4o4irVTZtc9xD-baL75a_-KuSYWlS24wv5JbDmUYTjdRNPWqN_sTdyY_SwJsLB4XwCjFsuNMWA4WsIW_SBPtuRoL5x0khbJwEgJOJ47Uk6IMqw7xnoNTL7RTRU_dO6CMaJb5n8ybFLHNNqMZ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "nextdoor",
  "results": [
    {
      "area": "San Francisco",
      "kind": "neighborhood",
      "name": "400 Alemany Blvd",
      "platform": "nextdoor",
      "url": "https://nextdoor.com/neighborhood/400alemanyblvd--san-francisco--ca/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of directory items returned in the current response. |
| `next_page_token` | Token to pass in the subsequent request to fetch the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `pagination.page` | The sequential number of the current response page. |
| `results[].area` | Name of the broader city or municipality where the entry is located. |
| `results[].kind` | Category of the directory entry, such as neighborhood. |
| `results[].name` | Public name of the neighborhood or directory listing. |
| `results[].url` | Direct public web address for the specific neighborhood or listing page. |

### Notes

- Provide a complete public Nextdoor city, neighborhood, or directory URL in the url parameter.
- Paginate through results by passing the next_page_token into page_token; tokens expire after 24 hours.
- The limit parameter controls row counts from 1 to 50, defaulting to 25.

### Pricing

$0.002084 per block of 25 rows: the default 25 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nextdoor/directory.json`](../../../catalog/models/nextdoor/directory.json) · Store page: https://www.sandbase.ai/model/nextdoor/directory
