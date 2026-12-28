# iQIYI Media Album Search API: pricing, parameters and code examples

`iqiyi/album` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Falbum#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for iQIYI movies, series, and variety show albums using keywords, titles, or cast names. Returns localized metadata, cast credits, viewer ratings, and direct playback links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=50 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Falbum#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Falbum#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/album", "keyword": "电影"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/album', {'keyword': '电影'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/album", {
  "keyword": "电影"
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
	result, err := c.Run(ctx, "iqiyi/album", sandbase.Params{
		"keyword": "电影",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/album` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lang` | string |  | Sets title display language for the album action using compact codes: zhcn, zhtw, enus, jajp, arsa, eses, idid, kokr, msmy, thth, or vivn. This parameter modifies localized metadata labels without requesting video…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `region` | string |  | Selects the content library region for the album action: intl (default), vn, th, id, my, tw, ph, sg, kr, or jp. Any other value returns 422. This parameter changes the regional media catalog rather than the interface…  |
| `keyword` | string | yes | Specifies search terms for the search action, or series, album, and cast-member names for the international album action. The album action does not fetch details directly from album URLs, and available libraries vary…  |
| `language` | string |  | Accepts a compatibility language code for title localization in the album action: zh_cn (default), zh_tw, en_us, id_id, ms_my, th_th, vi_vn, ko_kr, ja_jp, es_es, or ar_sa. When both this parameter and lang are…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns media entries from the iQIYI catalog that match a search term, series name, or cast member. Responses provide media classifications, episode listings, cast roles, durations, and streaming URLs. Queries require a search keyword and support regional library filters and language display codes.

### Use cases

- Locating streaming titles and direct playback URLs across regional iQIYI catalogs.
- Extracting actor credits, roles, and profile URLs for film and television productions.
- Retrieving episode counts and release dates for drama series and variety shows.
- Monitoring viewer review ratings and maturity content ratings across international releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/album" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "电影"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search terms for the search action, or series, album, and cast-member names for the international album action. The album action does not fetch details directly from album URLs, and available libraries vary by region. |
| `lang` | string | No | Sets title display language for the album action using compact codes: zhcn, zhtw, enus, jajp, arsa, eses, idid, kokr, msmy, thth, or vivn. This parameter modifies localized metadata labels without requesting video subtitles or altering content library regions. |
| `language` | string | No | Accepts a compatibility language code for title localization in the album action: zh_cn (default), zh_tw, en_us, id_id, ms_my, th_th, vi_vn, ko_kr, ja_jp, es_es, or ar_sa. When both this parameter and lang are supplied, lang takes precedence; do not mix code formats across the two parameters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `region` | string | No | Selects the content library region for the album action: intl (default), vn, th, id, my, tw, ph, sg, kr, or jp. Any other value returns 422. This parameter changes the regional media catalog rather than the interface language. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "album",
  "count": 10,
  "next_page_token": "pt1.3LvbkltTv30xIS2rF3-NRhRZL4PH_BxH2pWCJW4DWqqubVj010s-XOc3fWWLxs5ZaZjJcDW6r9kadcQ2pRjFMmU56c3lM3urHhFa8OCdrdDZNBvUDTN0K2WzRkYtfYF_VI8x6frrRnMyx8F8Dwk7gEMTa...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "iqiyi",
  "results": [
    {
      "cast": [
        {
          "image_url": "http://pic4.iqiyipic.com/image/20250606/5c/6c/p_216368005_m_601.jpg",
          "name": "贾斯汀·弗莱彻",
          "role": "mainActor",
          "url": "https://www.iq.com/star/%E8%B4%BE%E6%96%AF%E6%B1%80-%E5%BC%97%E8%8E%B1%E5%BD%BB-justin-fletcher-216368005?lang=zh_cn"
        }
      ],
      "content_rating": "13+",
      "duration_sec": 5103,
      "duration_seconds": 5103,
      "id": "394162800",
      "image_url": "http://pic2.iqiyipic.com/image/20251202/cf/44/v_109440751_m_601_m11.jpg",
      "is_series": false,
      "platform": "iqiyi",
      "play_url": "https://www.iq.com/play/%E5%B0%8F%E7%BE%8A%E8%82%96%E6%81%A9%E5%A4%A7%E7%94%B5%E5%BD%B1-2015-19rro5fml8?lang=zh_cn",
      "rating": 8.2,
      "rating_scale": 10,
      "release_date": "2015-07-17",
      "title": "小羊肖恩大电影",
      "type": "Movie",
      "year": 2015
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier assigned to the media album or video. |
| `results[].title` | Localized display title of the media entry. |
| `results[].type` | Content category of the media, such as Movie or Variety show. |
| `results[].is_series` | Boolean indicator showing true for episodic shows and false for standalone films. |
| `results[].rating` | Audience review score on the platform out of the scale specified in rating_scale. |
| `results[].play_url` | Direct URL to stream the media content on iQIYI. |
| `results[].cast[].name` | Full name of the actor, host, or participant. |
| `results[].cast[].role` | Role category for the contributor, such as mainActor, actor, or host. |
| `results[].episodes[].name` | Title of an individual episode within a series. |

### Notes

- Regional media libraries are selected using the region parameter with values intl, vn, th, id, my, tw, ph, sg, kr, or jp; any other code returns a 422 error.
- Metadata title language can be set with lang or language, with lang taking precedence when both are supplied.
- Pagination is handled via page_token, which remains valid for 24 hours and is absent on the final page of results.
- The limit parameter accepts integer values from 1 to 50, defaulting to 10.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/album.json`](../../../catalog/models/iqiyi/album.json) · Store page: https://www.sandbase.ai/model/iqiyi/album
