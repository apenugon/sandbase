# Pinterest Board Search API: pricing, parameters and code examples

`pinterest/board-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-search#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

Search Pinterest boards by keyword and retrieve board metadata, pin counts, and owner details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-search", "keyword": "home decor"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-search', {'keyword': 'home decor'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-search", {
  "keyword": "home decor"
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
	result, err := c.Run(ctx, "pinterest/board-search", sandbase.Params{
		"keyword": "home decor",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/board-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search Pinterest boards for, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns a list of Pinterest boards matching a search query. Each result includes details such as board identifiers, pin counts, cover images, and creator profile information. It requires a search keyword up to 100 characters and accepts an optional page token for navigation.

### Use cases

- Discover influential Pinterest boards focused on specific niche topics or categories.
- Monitor competitor activity and content volume across curated theme boards.
- Gather board URLs and metadata for visual research or mood board curation.
- Track board pin counts and rankings for specific target keywords over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "home decor"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to search Pinterest boards for, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_search",
  "count": 50,
  "next_page_token": "pt1.pZsa0A6kZXJitujAUYpajUulSD_yrdA4NZCgyCfXjh8X8DRdIxmhfN7g0UQhJvvFGU3H8-9xNUrHN2ntxNtEMoJlKZlIcGRdH0MZplfjUtTPexjqnrbN_d2i_wcmVsYMtvP2vNmQNzTWo5Xih3xTpddNR...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "collaborator_count": 0,
      "collected_at": "2026-12-27T18:14:50+00:00",
      "cover_image_url": "https://i.pinimg.com/474x/e1/69/41/e16941e83173f686e63f820b7a44a577.jpg",
      "id": "97109004404526074",
      "is_collaborative": false,
      "name": "Home Decor",
      "owner_avatar_url": "https://i.pinimg.com/140x140_RS/5c/33/ff/5c33ffaa3e357324c680b138b98b6af0.jpg",
      "owner_id": "97109073123608972",
      "owner_name": "1stDibs",
      "owner_url": "https://www.pinterest.com/1stdibs/",
      "owner_username": "1stdibs",
      "pin_count": 1776,
      "platform": "pinterest",
      "privacy": "public",
      "rank": 1,
      "section_count": 0,
      "url": "https://www.pinterest.com/1stdibs/home-decor/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the Pinterest board. |
| `results[].name` | Title of the board. |
| `results[].url` | Direct URL to the board on Pinterest. |
| `results[].pin_count` | Total number of pins saved inside the board. |
| `results[].cover_image_url` | URL for the board cover image. |
| `results[].owner_name` | Display name of the user or brand who owns the board. |
| `results[].owner_username` | Pinterest handle of the board owner. |
| `results[].rank` | Placement position of the board within the search results. |
| `next_page_token` | Pagination token required to retrieve the next page of board results. |

### Notes

- The keyword parameter accepts query strings up to 100 characters.
- Leave out page_token for the first page, then provide next_page_token from the prior response to fetch the next page.
- Keep all other request parameters identical across calls when fetching additional pages.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-search.json`](../../../catalog/models/pinterest/board-search.json) · Store page: https://www.sandbase.ai/model/pinterest/board-search
