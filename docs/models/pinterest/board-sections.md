# Pinterest Board Sections API: pricing, parameters and code examples

`pinterest/board-sections` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-sections#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List the sections organized within a specific Pinterest board using its URL or path.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-sections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-sections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-sections", "url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-sections', {'url': 'https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-sections", {
  "url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/"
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
	result, err := c.Run(ctx, "pinterest/board-sections", sandbase.Params{
		"url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/board-sections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint retrieves the individual sections organized inside a given Pinterest board. It requires a Pinterest board URL or relative path, with optional pagination tokens for navigating multi-page results. The response includes section titles, pin counts, identifiers, and preview image links.

### Use cases

- Extract category breakdowns and sub-topics from organized brand boards.
- Monitor pin volume distribution across different sections within a board.
- Collect preview images and direct section URLs for content curation feeds.
- Map the folder structure of curated boards for cataloging and analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-sections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_sections",
  "count": 1,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "pinterest",
  "results": [
    {
      "board_id": "424605139808130646",
      "collected_at": "2026-12-27T18:15:10+00:00",
      "id": "4029117239085725504",
      "name": "Brought to you by GLAMNETIC",
      "pin_count": 2,
      "platform": "pinterest",
      "preview_image_urls": [
        "https://i.pinimg.com/originals/1f/6d/1f/1f6d1fdbcf85c86ad11d474c62d0004a.jpg"
      ],
      "rank": 1,
      "slug": "brought-to-you-by-glamnetic",
      "url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/brought-to-you-by-glamnetic/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of board sections returned in the current response. |
| `next_page_token` | Pagination token to pass in subsequent requests for the next page of results, or null when finished. |
| `results[].id` | Unique identifier of the board section. |
| `results[].board_id` | Identifier of the parent Pinterest board. |
| `results[].name` | Display title of the board section. |
| `results[].pin_count` | Number of pins saved within the section. |
| `results[].preview_image_urls[]` | Image URL representing content saved inside the section. |
| `results[].url` | Full web link to the board section on Pinterest. |

### Notes

- Accepts full Pinterest board URLs or relative path strings in the url parameter.
- Omit page_token for the initial request, then pass the previous next_page_token value to fetch the next set of sections.
- A next_page_token value of null or a has_more value of false indicates that all sections have been retrieved.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-sections.json`](../../../catalog/models/pinterest/board-sections.json) · Store page: https://www.sandbase.ai/model/pinterest/board-sections
