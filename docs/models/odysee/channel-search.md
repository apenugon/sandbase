# Odysee Channel Search API: pricing, parameters and code examples

`odysee/channel-search` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fchannel-search#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

Search Odysee channels matching a keyword to retrieve channel profiles, follower counts, and descriptions. Each query returns up to 20 ranked channels per page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fchannel-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fchannel-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/channel-search", "keyword": "linux"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/channel-search', {'keyword': 'linux'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/channel-search", {
  "keyword": "linux"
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
	result, err := c.Run(ctx, "odysee/channel-search", sandbase.Params{
		"keyword": "linux",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/channel-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in channel names and descriptions, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

Search Odysee channels matching a specified query term across channel names and descriptions. The response supplies profile details, follower counts, thumbnails, and direct links. Requests accept an optional page token to iterate through subsequent result pages.

### Use cases

- Discover relevant channels across specific topics or niches on Odysee.
- Track follower numbers and rankings for competing channels in a target category.
- Index channel profile links and bios into a centralized media directory.
- Monitor brand name mentions and new channel appearances over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/channel-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "linux"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in channel names and descriptions, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_search",
  "count": 20,
  "next_page_token": "pt1.5SX4U3v2qizAuIxfnoNdC3fcz2iSX2yF-N5jGO3neeGZ4Tblga4fBKaZ6djPSEzafvputkHqHhuJupWigIuueoBDe9RI2xT4Eailtz2B8V7mS-0HDeNO2QIfz5wX4-bQ4B6IQOx57MpFAQLB_ch-149sU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_name": "@Linux",
      "created_at": "2023-01-26T19:50:41+00:00",
      "description": "Linux / free software related material +more.\n\nLinux PC operating systems are an excellent choice switching away from Microsoft Windows or Apple's macOS.\n\nLi...",
      "follower_count": 854,
      "id": "180135708f623e05571c70bd79dfa751c4ed5981",
      "platform": "odysee",
      "rank": 1,
      "thumbnail_url": "https://spee.ch/9/63a3ad14-e08c-411e-91e1-75e4f9cad896.jpg",
      "title": "Linux",
      "url": "https://odysee.com/@Linux:180135708f623e05571c70bd79dfa751c4ed5981"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of channel results returned in the current page. |
| `next_page_token` | Cursor string to provide as page_token in the subsequent call for the next page of results. |
| `pagination.has_more` | Boolean indicating whether additional result pages remain available. |
| `results[].channel_name` | Handle of the channel, including the leading symbol. |
| `results[].title` | Display title of the channel. |
| `results[].follower_count` | Total number of followers associated with the channel. |
| `results[].description` | Channel bio or description text. |
| `results[].created_at` | Timestamp indicating when the channel was established. |
| `results[].url` | Direct URL pointing to the channel page on Odysee. |

### Notes

- Keywords can contain up to 100 characters.
- Each call returns up to 20 channels.
- To retrieve subsequent pages, supply the next_page_token from the previous response as page_token.
- The last page of results contains no next_page_token.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/channel-search.json`](../../../catalog/models/odysee/channel-search.json) · Store page: https://www.sandbase.ai/model/odysee/channel-search
