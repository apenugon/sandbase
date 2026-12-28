# Douyin Video Transcripts API: pricing, parameters and code examples

`douyin/transcript` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Ftranscript#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get spoken audio transcripts, timestamped segments, and engagement metrics for a Douyin video using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Ftranscript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Ftranscript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/transcript", "url": "https://www.douyin.com/video/7718372448168693018"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/transcript', {'url': 'https://www.douyin.com/video/7718372448168693018'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/transcript", {
  "url": "https://www.douyin.com/video/7718372448168693018"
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
	result, err := c.Run(ctx, "douyin/transcript", sandbase.Params{
		"url": "https://www.douyin.com/video/7718372448168693018",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Full URL of the target Douyin video, formatted as https://www.douyin.com/video/<video_id>. Do not pass user profile or search page URLs. If the video does not exist or cannot be viewed, the call returns 200 with an…  |
| `preset` | string |  | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds),…  |
| `extract` | string |  | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores.…  |

## Details

This endpoint returns the transcribed speech and metadata for a specific Douyin video. It requires a direct Douyin video URL, with optional parameters to extract custom attributes or run structured analysis steps. Output includes complete transcripts, segment-level timestamps, author details, and engagement counts.

### Use cases

- Index Douyin video dialogue for keyword search across large video catalogs.
- Extract product mentions and selling points from influencer promotional videos.
- Generate subtitle tracks using segment start and end timestamps.
- Monitor public trends by evaluating spoken topics across news and media clips.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.douyin.com/video/7718372448168693018"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Full URL of the target Douyin video, formatted as https://www.douyin.com/video/<video_id>. Do not pass user profile or search page URLs. If the video does not exist or cannot be viewed, the call returns 200 with an empty result and empty_reason set to post_unavailable, and the request is charged as one call; a repeat for the same video within 1 hour returns that same result and is charged the same way. If the audio was transcribed and nobody speaks, the call returns 200 with an empty result and empty_reason set to no_speech, and the request is charged as one call; a repeat for the same video within 1 hour returns that same result and is not charged again. If the video has no transcript of its own speech (for example, an image post or a video with no audio), it returns 422 no_transcript; if the video is longer than 30 minutes, it returns 422 media_too_long. For these two, sending the same video again gives the same answer; a repeat within 1 hour returns it straight away. Mandarin, Cantonese, English, Japanese and Korean speech is supported; in other languages the transcript may be wrong, or the call may return no_speech or 422 no_transcript. |
| `extract` | string | No | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores. Values come back in the row's postprocess.result.fields; a field the transcript doesn't mention is null. Costs an extra $0.004 per transcript ($4 per 1,000), charged only when the step succeeds, not when it fails, every field is null, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass extract or preset, not both. |
| `preset` | string | No | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds), selling_points (products mentioned, with their selling points, price or offer, and call to action) or chapters (chapters with start time, title and summary). summary, quotes and selling_points cost an extra $0.002 per transcript ($2 per 1,000); chapters costs an extra $0.004 ($4 per 1,000). The extra is charged only when the step succeeds, not when it fails, finds nothing, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass preset or extract, not both. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "transcript",
  "platform": "douyin",
  "results": {
    "author_avatar": "https://p3-pc.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-i-0813c000-ce_os7G9kXLqEnAAAEeSCxFwDoEIKDAi3AQdwfYh3.jpeg?from=327834062",
    "author_follower_count": 189538243,
    "author_like_count": 14435508101,
    "author_name": "央视新闻",
    "collect_count": 4735,
    "comment_count": 82,
    "duration_sec": 64,
    "duration_seconds": 64,
    "id": "7718372448168693018",
    "like_count": 73443,
    "platform": "douyin",
    "posted_at": "2026-12-12T11:07:17+00:00",
    "segments": [
      {
        "end": 20.047,
        "start": 0.002,
        "text": "前几天啊这个减肥针获是永久失明，冲上了热搜。那作为这个减肥针的使用者之一啊，我也是吓了一跳，赶紧去查来原文咨询了专家。那先说结论，这个使用GLP one类药物啊，可能增加一种罕见眼病的发生风险，而这种眼病在严重时可能会造成永久性的视力损伤，但这并不代表使用这类药物就。"
      }
    ],
    "share_count": 45097,
    "text": "前几天啊这个减肥针获是永久失明，冲上了热搜。那作为这个减肥针的使用者之一啊，我也是吓了一跳，赶紧去查来原文咨询了专家。那先说结论，这个使用GLP one类药物啊，可能增加一种罕见眼病的发生风险，而这种眼病在严重时可能会造成永久性的视力损伤，但这并不代表使用这类药物就。\n一定会失明。\n那临床数据显示啊，接受GLP ...",
    "title": "“减肥针会致失明”，是真的吗？风险到底在哪里？记者查原文、问专家，一次给您讲清。 （总台央视记者 李仲博 李晗 马源景）#媒体原创",
    "url": "https://www.douyin.com/video/7718372448168693018",
    "video_url": "https://v5-dy-ov-experiment.zjcdn.com/12a94a8f7454609c3e4de3832898f0be/6b314fa8/video/tos/cn/tos-cn-ve-15/owLDqI4WOA6eBF5gIEklw7WCas6eIfG6BcsAQG/?a=6383&ch=2..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the Douyin video. |
| `results.title` | Title and caption text of the video post. |
| `results.text` | Full transcribed speech from the video audio. |
| `results.segments[].start` | Start time of the speech segment in seconds. |
| `results.segments[].end` | End time of the speech segment in seconds. |
| `results.segments[].text` | Transcribed text corresponding to the specific time segment. |
| `results.author_name` | Display name of the account that posted the video. |
| `results.duration_seconds` | Total duration of the video in seconds. |

### Notes

- Target URLs must follow the https://www.douyin.com/video/<video_id> format without routing to profiles or search feeds.
- Videos longer than 30 minutes, image slideshows, or videos without speech return an error status or empty results with an explanatory code.
- Supported speech languages include Mandarin Chinese, Cantonese, English, Japanese, and Korean.
- You can supply either the extract parameter or the preset parameter in a single request, but not both.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/transcript.json`](../../../catalog/models/douyin/transcript.json) · Store page: https://www.sandbase.ai/model/douyin/transcript
