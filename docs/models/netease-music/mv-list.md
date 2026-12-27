# NetEase Cloud Music Videos API: pricing, parameters and code examples

`netease-music/mv-list` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fmv-list#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

List music videos from NetEase Cloud Music with filters for artist region and video category, sorted by popularity or recency.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/mv-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/mv-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("netease-music/mv-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "netease-music/mv-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/netease-music/mv-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Region of the artist: all (default), chinese, mainland, hong_kong_taiwan, western, japanese or korean.  |
| `sort` | string |  | Order: rising (default), hot or newest.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |
| `video_type` | string |  | Kind of video: all (default), official, original_sound, live or netease (made by NetEase).  |

## Details

This endpoint returns music video entries from the NetEase Cloud Music catalog, complete with artist metadata, play counts, runtimes, and cover art URLs. Callers can filter by geographical region and production category, as well as sort by rising, popular, or recent releases. Responses provide 30 items per request and support cursor-based pagination.

### Use cases

- Track trending music videos across regional markets such as Western, Japanese, or Korean releases.
- Monitor play counts and rankings for specific artists over time.
- Build feeds of live performances and official music videos for media libraries.
- Collect video metadata including runtimes, titles, and cover art for music cataloging.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/mv-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Region of the artist: all (default), chinese, mainland, hong_kong_taiwan, western, japanese or korean. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: rising (default), hot or newest. |
| `video_type` | string | No | Kind of video: all (default), official, original_sound, live or netease (made by NetEase). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "mv_list",
  "count": 30,
  "next_page_token": "pt1.EjEqwKX6EYc3CujXM3dCQTGNfnIbaS8MeaO1XjuIaz8ER7R9UJSwqO2SnPROHkR1kin_cc1gl0g1oRgBuTZHo6Ubh4gXXl1F-RbeviPznQy5TuGXiwyh_DmHGLZG5_yZvjaNHp1V1koU424n-At_C-XsL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "artist_id": "14486166",
      "artist_name": "Ava Max",
      "collected_at": "2026-12-27T09:05:24+00:00",
      "cover_url": "https://p1.music.126.net/hd-tl1mfW9WWitqv3gDzKw==/109951164905983653.jpg",
      "duration_sec": "181",
      "duration_seconds": "181",
      "id": "10928178",
      "platform": "netease_music",
      "play_count": 3388854,
      "rank": 1,
      "title": "Salt (歌词版)",
      "url": "https://music.163.com/#/mv?id=10928178"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of video records returned in the current page. |
| `next_page_token` | Pagination cursor string to pass in the subsequent call. |
| `pagination.has_more` | Indicates whether additional pages exist. |
| `results[].id` | Unique identifier of the music video. |
| `results[].title` | Title of the music video. |
| `results[].artist_name` | Name of the performing artist. |
| `results[].play_count` | Total view count for the music video. |
| `results[].duration_seconds` | Length of the video measured in seconds. |
| `results[].rank` | Numerical rank of the video within the active sort order. |
| `results[].url` | Web address of the video page on NetEase Cloud Music. |

### Notes

- Leave page_token empty for the first request, then pass next_page_token into page_token for subsequent pages alongside identical filter parameters.
- Responses return 30 items per page, and the final page omits next_page_token.
- The area parameter accepts all, chinese, mainland, hong_kong_taiwan, western, japanese, or korean.
- The video_type parameter accepts all, official, original_sound, live, or netease.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/mv-list.json`](../../../catalog/models/netease-music/mv-list.json) · Store page: https://www.sandbase.ai/model/netease-music/mv-list
