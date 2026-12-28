# Pinterest Today Tab Stories API: pricing, parameters and code examples

`pinterest/today-articles` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftoday-articles#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List curated editorial articles and trending stories featured on the Pinterest Today tab without requiring any input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftoday-articles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftoday-articles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/today-articles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/today-articles', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/today-articles", {});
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
	result, err := c.Run(ctx, "pinterest/today-articles", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/today-articles` with the body above minus `model`.

## Details

This endpoint returns daily curated stories and featured collections from the Pinterest Today tab. Each item contains headline text, subtitles, ranking position, associated board identifiers, and cover image URLs. The request does not take any query parameters or body payload.

### Use cases

- Track trending editorial topics highlighted daily on Pinterest.
- Monitor seasonal campaign themes and featured lifestyle ideas.
- Aggregate daily inspiration articles into external discovery feeds.
- Analyze changes in daily content rankings and curated categories over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/today-articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "today_articles",
  "count": 7,
  "platform": "pinterest",
  "results": [
    {
      "board_id": "710161503681753824",
      "collected_at": "2026-12-27T18:16:15+00:00",
      "cover_image_url": "https://i.pinimg.com/originals/8b/fc/fb/8bfcfb2ac71adb6a77e8f9ab75fa22be.jpg",
      "date_label": "December 27, 2026",
      "edition_subtitle": "Stay Inspired",
      "platform": "pinterest",
      "rank": 1,
      "subtitle": "Holiday treats",
      "title": "Build the best brr basket",
      "url": "https://www.pinterest.com/Crafts/build-the-best-brr-basket/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of stories returned in the response. |
| `results[].rank` | Display position of the story in the Today feed. |
| `results[].title` | Primary headline text of the story. |
| `results[].subtitle` | Secondary label or category description for the article. |
| `results[].edition_subtitle` | Theme label for the current daily edition. |
| `results[].board_id` | Unique identifier of the Pinterest board linked to the story. |
| `results[].cover_image_url` | Direct URL to the featured banner image. |
| `results[].url` | Web link to the article page on Pinterest. |
| `results[].date_label` | Formatted calendar date text associated with the edition. |

### Notes

- Accepts an empty JSON object as no input parameters are supported.
- Results reflect the editorial content active on the platform at the time of the query.
- Items in the results array are ordered according to their rank value.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/today-articles.json`](../../../catalog/models/pinterest/today-articles.json) · Store page: https://www.sandbase.ai/model/pinterest/today-articles
