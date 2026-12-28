# Maoyan Most Anticipated Films API: pricing, parameters and code examples

`maoyan/most-expected` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fmost-expected#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List upcoming theatrical releases ranked by user wish counts for a specified city on Maoyan.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmost-expected#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmost-expected#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/most-expected", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/most-expected', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/most-expected", {
  "city_id": "1"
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
	result, err := c.Run(ctx, "maoyan/most-expected", sandbase.Params{
		"city_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/most-expected` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns Maoyan's most anticipated movie rankings for a designated city, ordered by user anticipation and wish count. It delivers 10 films per page with basic metadata including title, poster image, ranking position, and release label. Requests require a numeric city identifier.

### Use cases

- Track audience interest for upcoming theatrical releases across major Chinese cities.
- Forecast opening weekend demand for unreleased films based on local wish counts.
- Select high-demand upcoming titles when planning regional cinema screen allocations.
- Populate regional entertainment discovery feeds with upcoming film release schedules.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/most-expected" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold 10 films. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "most_expected",
  "count": 10,
  "next_page_token": "pt1.N2TDeORFIGvigBt_hmdVCKOXOCaYKLlhXRezkiJJ2PJqTbL4vqhBb22zcwHKnShj7rr0Fa5P7h3vGQZCp2qZlpA76DfwedBNfanYawfEthIxqDAFVJygwyUgkJgUuuU302GJpxf97WPphxD-KBAVUdKay...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "cast": [],
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:11+00:00",
      "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429581415dc8b6b1b3d69f843635182728ab.jpg?imageMogr2/quality/80",
      "id": "1893808",
      "platform": "maoyan",
      "rank": 1,
      "release_label": "12月31日 周四",
      "title": "五月天 5525 大电影：昨日重现",
      "total_count": 62,
      "url": "https://m.maoyan.com/asgard/movie/1893808",
      "versions": [],
      "wish_count": 87921
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of film records returned in the current response page. |
| `next_page_token` | Token used to request the subsequent page of ranking results. |
| `pagination.has_more` | Boolean indicator showing if more pages of chart entries are available. |
| `results[].id` | Unique Maoyan identifier for the movie. |
| `results[].title` | Title of the unreleased film. |
| `results[].rank` | Position of the film on the anticipation chart for the requested city. |
| `results[].wish_count` | Total number of users who added the movie to their watchlist. |
| `results[].release_label` | Display text indicating the scheduled release date and day of the week. |
| `results[].cover_url` | Web link to the promotional poster image for the movie. |
| `results[].total_count` | Total number of films included on the full anticipation chart for the city. |

### Notes

- The city_id parameter accepts a numeric string corresponding to a Maoyan city identifier, such as 1 for Beijing or 10 for Shanghai.
- Pagination returns 10 films per call; pass next_page_token into page_token on the next request until next_page_token is absent.
- Chart entries provide minimal film information; fuller metadata requires querying the dedicated movie detail endpoint using results[].id.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/most-expected.json`](../../../catalog/models/maoyan/most-expected.json) · Store page: https://www.sandbase.ai/model/maoyan/most-expected
