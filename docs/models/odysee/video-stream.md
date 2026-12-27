# Odysee Video Stream Link API: pricing, parameters and code examples

`odysee/video-stream` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fvideo-stream#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Get the direct media stream URL for an Odysee video using its web link or LBRY URI.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/video-stream", "url": "https://odysee.com/@Lilllyu:2/FortuneSeller:a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/video-stream', {'url': 'https://odysee.com/@Lilllyu:2/FortuneSeller:a'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("odysee/video-stream", {
  "url": "https://odysee.com/@Lilllyu:2/FortuneSeller:a"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "odysee/video-stream", sandbase.Params{
	"url": "https://odysee.com/@Lilllyu:2/FortuneSeller:a",
})
```

Same call via the path form: `POST /v1/api/odysee/video-stream` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The video's Odysee link, such as https://odysee.com/@Lilllyu:2/FortuneSeller:a, or its lbry:// address.  |

## Details

This API resolves direct media file URLs for videos hosted on Odysee. It accepts a single video page URL or an LBRY protocol address as input. The returned data provides direct access to the stream file along with canonical URI identifiers.

### Use cases

- Play Odysee videos directly inside custom web or mobile media players.
- Download video files for offline storage and local backup.
- Inspect raw media endpoint URLs and associated LBRY canonical identifiers.
- Extract media files for automated audio transcription or video analysis pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/video-stream" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://odysee.com/@Lilllyu:2/FortuneSeller:a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The video's Odysee link, such as https://odysee.com/@Lilllyu:2/FortuneSeller:a, or its lbry:// address. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_stream",
  "platform": "odysee",
  "results": {
    "collected_at": "2026-12-27T08:42:22+00:00",
    "platform": "odysee",
    "stream_url": "https://player.odycdn.com/v6/streams/a235d1d8365baa6a494c86b04d2e1ea8ba0b492c/de5dbb.mp4",
    "uri": "lbry://@Lilllyu#2/FortuneSeller#a",
    "url": "https://odysee.com/@Lilllyu:2/FortuneSeller:a"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation executed by the endpoint. |
| `platform` | The platform targeted by the request. |
| `results` | The container object holding the video stream details. |
| `results.collected_at` | The timestamp indicating when the video stream data was retrieved. |
| `results.platform` | The platform name associated with the retrieved stream. |
| `results.stream_url` | The direct URL to the playable media file. |
| `results.uri` | The canonical LBRY protocol address for the video claim. |
| `results.url` | The original web page link for the Odysee video. |

### Notes

- Accepts standard Odysee web URLs or addresses using the lbry:// scheme.
- Each request evaluates exactly one video URL at a time.
- Direct stream URLs point to media files such as MP4 formats.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/video-stream.json`](../../../catalog/models/odysee/video-stream.json) · Store page: https://www.sandbase.ai/model/odysee/video-stream
