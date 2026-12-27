# Twitch Get Video API: pricing, parameters and code examples

`twitch/get-video` · data API · Twitch · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/twitch.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitch%2Fget-video#inspect)

**Price:** about $0.01 per call · **Modes:** sync

When you have a video id or a twitch.tv/videos/<id> URL and need its metadata and timeline before fetching playback.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitch/get-video"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitch/get-video', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("twitch/get-video", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "twitch/get-video", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/twitch/get-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted twitch.tv/videos/<id> URL; alternative to the identifier field.  |
| `video_id` | string |  | Numeric video (VOD) id, as in `www.twitch.tv/videos/<id>`. Pattern: ^[0-9]{1,20}$.  |

## Details

This API retrieves detailed metadata and timeline data for a single Twitch video (VOD). It returns attributes such as broadcast status, runtime, view counts, game categories, chapter marks, muted audio segments, and storyboard preview URLs. Requests require either a numeric video ID or a standard Twitch video URL.

### Use cases

- Verify VOD duration, status, and recording timestamps before scheduling archival downloads.
- Locate game category transitions and chapter markers across a multi-hour broadcast.
- Identify DMCA-muted audio timestamp ranges before generating highlights or clips.
- Fetch storyboard URLs to render interactive scrub bar thumbnails in custom video players.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitch/get-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id": "2969406777"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | A pasted twitch.tv/videos/<id> URL; alternative to the identifier field. |
| `video_id` | string | No | Numeric video (VOD) id, as in `www.twitch.tv/videos/<id>`. Pattern: ^[0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "box_art_url_template": "https://static-cdn.jtvnw.net/ttv-boxart/491931_IGDB-{width}x{height}.jpg",
  "chapters": [],
  "muted_segments": [],
  "observed_at_ms": 1798333353750,
  "owner": {
    "display_name": "shroud",
    "id": "37402112",
    "is_affiliate": false,
    "is_partner": true,
    "login": "shroud",
    "profile_image_url": "https://static-cdn.jtvnw.net/jtv_user_pictures/c754eebf-745b-4e0a-814a-10bcaecaabbc-profile_image-70x70.png",
    "url": "https://www.twitch.tv/shroud"
  },
  "source": "twitch.tv",
  "tags": [],
  "video": {
    "animated_preview_url": "https://d2nvs31859zcd8.cloudfront.net/156b71ad523c5f6879c0_shroud_318173138551_1798303029/storyboards/2969406777-strip-0.jpg",
    "broadcast_type": "ARCHIVE",
    "created_at": "2026-12-26T16:37:14Z",
    "description": null,
    "game": {
      "display_name": "Escape from Tarkov",
      "id": "491931",
      "slug": "escape-from-tarkov",
      "url": "https://www.twitch.tv/directory/category/escape-from-tarkov"
    },
    "id": "2969406777",
    "language": "en",
    "length_seconds": 30319,
    "published_at": "2026-12-26T16:37:14Z",
    "recorded_at": "2026-12-26T16:37:13Z",
    "status": "RECORDING",
    "storage_path": "156b71ad523c5f6879c0_shroud_318173138551_1798303029",
    "storyboard_info_url": "https://d2nvs31859zcd8.cloudfront.net/156b71ad523c5f6879c0_shroud_318173138551_1798303029/storyboards/2969406777-info.json",
    "thumbnail_url": "https://vod-secure.twitch.tv/_404/404_processing_640x360.png",
    "title": "HAPPY HOLIDAYS!! I NEED A FPS IN MY LIFE SO HERE WE ARE !!",
    "url": "https://www.twitch.tv/videos/2969406777",
    "view_count": 827
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `video.id` | Unique numeric identifier of the video as a string. |
| `video.title` | Title of the video broadcast. |
| `video.length_seconds` | Total duration of the video measured in seconds. |
| `video.status` | Processing status of the video, such as RECORDING. |
| `video.game.display_name` | Name of the game or stream category associated with the video. |
| `owner.login` | Lowercase username of the Twitch channel that owns the video. |
| `chapters` | List of chapter markers noting category changes with offset and duration. |
| `muted_segments` | List of time intervals where audio was muted due to copyright detections. |
| `video.storyboard_info_url` | URL to the storyboard manifest JSON used to display seek-bar preview images. |

### Notes

- Provide either `video_id` (a numeric string) or `url` (in the format `https://www.twitch.tv/videos/<id>`).
- The `chapters` and `muted_segments` arrays return empty if no category switches or audio mutes occurred.
- To retrieve historical chat messages recorded during this broadcast, use [twitch/get-video-chat](/apis/twitch/get-video-chat).
- To find video IDs for a specific creator, use [twitch/list-channel-videos](/apis/twitch/list-channel-videos).
- Data comes from Twitch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitch/get-video.json`](../../../catalog/models/twitch/get-video.json) · Store page: https://www.sandbase.ai/model/twitch/get-video
