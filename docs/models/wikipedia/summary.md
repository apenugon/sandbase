# Wikipedia Article Summary API: pricing, parameters and code examples

`wikipedia/summary` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Fsummary#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get the opening summary, descriptive metadata, coordinates, and preview images for a Wikipedia article using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fsummary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fsummary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/summary", "url": "https://en.wikipedia.org/wiki/Singapore"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/summary', {'url': 'https://en.wikipedia.org/wiki/Singapore'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/summary", {
  "url": "https://en.wikipedia.org/wiki/Singapore"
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
	result, err := c.Run(ctx, "wikipedia/summary", sandbase.Params{
		"url": "https://en.wikipedia.org/wiki/Singapore",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Singapore; mobile links work too.  |

## Details

This endpoint returns a summary card for a given Wikipedia page, including its introductory paragraph, images, and identifiers. It requires a standard or mobile Wikipedia article link in any language. Articles lacking certain attributes, such as geographic coordinates, omit those fields.

### Use cases

- Displaying preview tooltips or summary cards when users hover over entity links.
- Extracting geographic coordinates and short overviews for location-based databases.
- Enriching knowledge graphs with Wikidata identifiers and primary article images.
- Pulling localized lead text and descriptions for multi-language knowledge bases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Singapore"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Singapore; mobile links work too. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "summary",
  "platform": "wikipedia",
  "results": {
    "collected_at": "2026-12-27T15:00:13+00:00",
    "description": "Island country in Southeast Asia",
    "id": "27318",
    "language": "en",
    "latitude": 1.28333333,
    "longitude": 103.83333333,
    "original_image_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/48/Flag_of_Singapore.svg/960px-Flag_of_Singapore.svg.png?utm_source=en.wikipedia.org&utm_campaign=api&u...",
    "platform": "wikipedia",
    "revision_id": "1392779965",
    "summary": "Singapore, officially the Republic of Singapore, is an island country and city-state in Southeast Asia. Its territory comprises a main island, over 60 satell...",
    "thumbnail_url": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/48/Flag_of_Singapore.svg/330px-Flag_of_Singapore.svg.png?utm_source=en.wikipedia.org&utm_campaign=api&u...",
    "title": "Singapore",
    "updated_at": "2026-12-22T02:56:10+00:00",
    "url": "https://en.wikipedia.org/wiki/Singapore",
    "wikidata_id": "Q334"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the Wikipedia article. |
| `results.description` | A brief one-line description of the topic. |
| `results.summary` | The opening paragraph or lead summary text of the article. |
| `results.thumbnail_url` | The URL of the downsized article preview image. |
| `results.original_image_url` | The URL of the full-resolution lead image. |
| `results.latitude` | The geographic latitude coordinate for articles representing physical places. |
| `results.longitude` | The geographic longitude coordinate for articles representing physical places. |
| `results.wikidata_id` | The unique entity identifier corresponding to the topic on Wikidata. |
| `results.revision_id` | The identifier for the specific article revision returned. |

### Notes

- Accepts full desktop or mobile Wikipedia URLs across any supported language edition.
- Optional attributes such as latitude and longitude are absent if the topic does not represent a geographic location.
- For the complete page content rather than the lead paragraph, use the full article endpoint.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/summary.json`](../../../catalog/models/wikipedia/summary.json) · Store page: https://www.sandbase.ai/model/wikipedia/summary
