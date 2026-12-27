# Odysee Related Videos API: pricing, parameters and code examples

`odysee/related-videos` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Frelated-videos#inspect)

**Price:** from $0.027 per run, depending on parameters · **Modes:** sync

Get a list of up to 30 videos related to a target video using its ID and title. Results include video metadata, channel information, and view counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.027 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/related-videos", "video_id": "3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28", "title": "Managing Processes On Linux"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/related-videos', {'video_id': '3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28', 'title': 'Managing Processes On Linux'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("odysee/related-videos", {
  "video_id": "3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28",
  "title": "Managing Processes On Linux"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "odysee/related-videos", sandbase.Params{
	"video_id": "3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28",
	"title": "Managing Processes On Linux",
})
```

Same call via the path form: `POST /v1/api/odysee/related-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `title` | string | yes | The title of the same video, from the same row as video_id.  |
| `video_id` | string | yes | The 40-character ID of the video, the id on search, category_videos or video results.  |

## Details

This endpoint returns recommendations and related videos for an Odysee video. Queries require both the 40-character video ID and the matching video title. An optional limit parameter restricts the number of returned items.

### Use cases

- Build automated recommendation sidebars for video viewing interfaces.
- Discover adjacent content topics and related channels for audience research.
- Track view counts and engagement on videos suggested alongside a specific title.
- Construct content graphs showing relationships between different videos on Odysee.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/related-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id": "3eaba2ceee58d11cd44b719e7e74c53e8a5f0c28", "title": "Managing Processes On Linux"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `video_id` | string | Yes | The 40-character ID of the video, the id on search, category_videos or video results. |
| `title` | string | Yes | The title of the same video, from the same row as video_id. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_videos",
  "count": 13,
  "platform": "odysee",
  "results": [
    {
      "channel_id": "8d497e7e96c789364c56aea7a35827d2dc1eea65",
      "channel_name": "@AlphaNerd",
      "description": "In this video I review \"Anonymous OS\" an Ubuntu based pentesting/hacktivist distro using the name of the most well known hacking group but not officially aff...",
      "duration_sec": 1409,
      "duration_seconds": 1409,
      "fee_amount": 0,
      "id": "e52f51704fa535f84b908711061fca7ec7f84ed4",
      "platform": "odysee",
      "published_at": "2026-12-13T00:00:00+00:00",
      "rank": 1,
      "thumbnail_url": "https://thumbnails.lbry.com/GlupTd2uEB0",
      "title": "I Tried This \"Hacker\" Distro So You Don't Have To",
      "url": "https://odysee.com/@AlphaNerd:8/i-tried-this-hacker-distro-so-you-don't:e",
      "view_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of related video results returned in the response. |
| `results[].id` | The unique 40-character identifier of the related video. |
| `results[].title` | The title of the related video. |
| `results[].channel_id` | The unique identifier of the channel that uploaded the video. |
| `results[].channel_name` | The display handle or name of the channel. |
| `results[].duration_seconds` | The total runtime of the video measured in seconds. |
| `results[].view_count` | The total recorded view count for the video. |
| `results[].rank` | The position rank of the video in the related recommendations list. |
| `results[].url` | The direct web link to the video on Odysee. |

### Notes

- Both video_id and title must match the exact values from a prior video query.
- Returns up to 30 related videos per call.
- The limit parameter accepts positive integers (≥1) to trim the number of items returned in the results array.

### Pricing

$0.027 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/related-videos.json`](../../../catalog/models/odysee/related-videos.json) · Store page: https://www.sandbase.ai/model/odysee/related-videos
