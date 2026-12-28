# Odysee Posts by Tag API: pricing, parameters and code examples

`odysee/tag` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Ftag#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List content posts matching a specified tag from Odysee. Accepts a tag name with optional sort and pagination parameters.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Ftag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Ftag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/tag", "tag": "science"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/tag', {'tag': 'science'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/tag", {
  "tag": "science"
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
	result, err := c.Run(ctx, "odysee/tag", sandbase.Params{
		"tag": "science",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/tag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | Specifies the content tag for the tag action, provided with or without a leading hash sign (#). This filters items matched to a structured tag and does not perform general full-text keyword searches.  |
| `sort` | string |  | Sorts content for the user_posts and tag actions. Allowed values are newest (sorts by post date) and popular (sorts by support amount metrics). Note that popular does not measure total view count or like count.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns content published on Odysee that matches a specific structured tag. Users supply a tag name, with or without a leading hash, to retrieve matched posts. Responses include metadata such as channel details, video durations, tags, and media URLs.

### Use cases

- Monitor newly posted videos associated with specific topic tags.
- Aggregate Odysee content feeds into external discovery interfaces.
- Track popular posts within niche categories using support metric sorting.
- Collect video metadata and channel handles for cross-platform research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/tag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "science"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | Specifies the content tag for the tag action, provided with or without a leading hash sign (#). This filters items matched to a structured tag and does not perform general full-text keyword searches. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts content for the user_posts and tag actions. Allowed values are newest (sorts by post date) and popular (sorts by support amount metrics). Note that popular does not measure total view count or like count. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag",
  "count": 20,
  "next_page_token": "pt1.BhaAoDr5eTzX-Lri_VKUqlSuKuaKlhsdXfKK_yfrrYHMbLe9r36cT-AkZzr21htI3OTTaOk29muxPtuYen30hfSRQDHnlJW-6s1puDBCEnsvTZmA2StywW6bO6AiapFTyZrmawropRAxx1vNXpQAcstz6...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "8cff61c1f879d4b4650ef954d3f9399f61d99fd4",
      "channel_name": "@MenithGilgalad",
      "channel_url": "https://odysee.com/@MenithGilgalad:8",
      "description": "This is an ongoing series, in which I am reading books and articles on subjects such as alternative history, science and the occult. The purpose of the serie...",
      "duration_sec": 5765,
      "duration_seconds": 5765,
      "id": "b2acef3be86b3d1566006b43578b66da3a206c12",
      "languages": [
        "en"
      ],
      "media_type": "video",
      "platform": "odysee",
      "published_at": "2026-12-27T06:11:41+00:00",
      "tags": [
        "occult"
      ],
      "thumbnail_url": "https://thumbs.odycdn.com/9901c9d8493af9a9c56bdb6a7ba11d6a.webp",
      "title": "Occult Readings  169 - Forbidden Science - part 15",
      "url": "https://odysee.com/@MenithGilgalad:8/Occult-Readings--169---Forbidden-Science---part-15:b"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the post. |
| `results[].title` | Title of the post. |
| `results[].url` | Web URL pointing directly to the post on Odysee. |
| `results[].channel_name` | Handle of the channel that owns the post. |
| `results[].channel_id` | Unique identifier of the channel. |
| `results[].duration_seconds` | Length of the video in seconds. |
| `results[].tags[]` | List of tags attached to the post. |
| `results[].published_at` | Timestamp indicating when the post appeared online. |
| `next_page_token` | Token passed into subsequent calls to fetch the next set of results. |

### Notes

- The tag parameter accepts strings with or without a leading hash sign and performs exact tag matches rather than full-text searches.
- Pagination uses next_page_token from the previous response, which remains valid for 24 hours.
- Results can be sorted by newest or popular, where popular ranks by support amount metrics rather than total view counts.
- The limit parameter accepts values from 1 to 200, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/tag.json`](../../../catalog/models/odysee/tag.json) · Store page: https://www.sandbase.ai/model/odysee/tag
