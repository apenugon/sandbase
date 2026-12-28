# Odysee Category Videos API: pricing, parameters and code examples

`odysee/category-videos` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fcategory-videos#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

List featured videos from Odysee channels organized by category and language.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fcategory-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fcategory-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/category-videos", "category": "technology"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/category-videos', {'category': 'technology'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/category-videos", {
  "category": "technology"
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
	result, err := c.Run(ctx, "odysee/category-videos", sandbase.Params{
		"category": "technology",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/category-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | trending (default), newest or most_supported.  |
| `category` | string | yes | One of 15 categories: primary_content, pop_culture, comedy, art, education, lifestyle, music, sports, gaming, spooky, universe, technology, spirituality, news_and_politics or finance.  |
| `language` | string |  | Language edition of the category: en (default), es, fr, de, it, ru, hi, zh or pt.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns video records from channels highlighted by Odysee across fifteen topic categories. It requires a category name and accepts optional parameters for language, sort order, and pagination tokens. Each record contains channel metadata, runtimes, URLs, and view ranks.

### Use cases

- Track trending video content across technology or gaming verticals.
- Build topical video feeds filtered by specific languages.
- Monitor featured channel activity and popular uploads over time.
- Collect video durations and thumbnails for media indexing systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/category-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "technology"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | One of 15 categories: primary_content, pop_culture, comedy, art, education, lifestyle, music, sports, gaming, spooky, universe, technology, spirituality, news_and_politics or finance. |
| `language` | string | No | Language edition of the category: en (default), es, fr, de, it, ru, hi, zh or pt. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | trending (default), newest or most_supported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_videos",
  "count": 20,
  "next_page_token": "pt1.4txs1KF-cIny57hVnmKI_OJ8kyXR5gCvm2vU5Xj8wOfGjQp4DEJBarHIixE-K21FTjENDHTKeL-Tgry3wzz5FqDXiQ6nDNj-zthRb8jwAanO7XiavTqLyLsr03E0aIzM0TKj8ENAacwZPr2qPtfng_Z5R...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "5af39f818f668d8c00943c9326c5201c4fe3c423",
      "channel_name": "@christitustech",
      "description": "...\nhttps://www.youtube.com/watch?v=tGPdsCvi6w8",
      "duration_sec": 15,
      "duration_seconds": 15,
      "id": "7c31d25ab7b0da9a7d54529f0357175b25551e65",
      "is_paid": false,
      "languages": [],
      "media_type": "video/mp4",
      "platform": "odysee",
      "published_at": "2026-12-04T00:00:00+00:00",
      "rank": 1,
      "repost_count": 0,
      "support_amount": 0,
      "thumbnail_url": "https://thumbnails.lbry.com/tGPdsCvi6w8",
      "title": "New LG Debloat Homescreen LG-Luma",
      "url": "https://odysee.com/@christitustech:5/new-lg-debloat-homescreen-lg-luma:7"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of video records returned in the current page. |
| `next_page_token` | Opaque string used to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].id` | Unique identifier of the video. |
| `results[].channel_name` | Display handle of the channel hosting the video. |
| `results[].title` | Headline title of the video. |
| `results[].duration_seconds` | Total runtime of the video measured in seconds. |
| `results[].url` | Direct web address for the video page on Odysee. |
| `results[].rank` | Numerical position of the video in the selected sort order. |

### Notes

- Responses return 20 items per page.
- For pagination, pass next_page_token as the page_token parameter on the next request with all other parameters unchanged.
- The category parameter requires one of the 15 supported values, such as technology, gaming, or finance.
- The sort parameter accepts trending, newest, or most_supported, defaulting to trending.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/category-videos.json`](../../../catalog/models/odysee/category-videos.json) · Store page: https://www.sandbase.ai/model/odysee/category-videos
