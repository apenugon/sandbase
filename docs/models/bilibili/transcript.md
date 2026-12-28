# Bilibili Video Transcripts API: pricing, parameters and code examples

`bilibili/transcript` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Ftranscript#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

Get speech-to-text transcripts and timestamped segments for Bilibili videos using a video link or BV ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftranscript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftranscript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/transcript", "url": "https://www.bilibili.com/video/BV11K421t7Xg"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/transcript', {'url': 'https://www.bilibili.com/video/BV11K421t7Xg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/transcript", {
  "url": "https://www.bilibili.com/video/BV11K421t7Xg"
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
	result, err := c.Run(ctx, "bilibili/transcript", sandbase.Params{
		"url": "https://www.bilibili.com/video/BV11K421t7Xg",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cid` | string |  | Optional: the numeric ID of the part, the cid of a video_parts row; the first part when left out.  |
| `url` | string | yes | A Bilibili video link such as https://www.bilibili.com/video/<BV ID>, an av link, or the BV ID itself. A video that does not exist or was taken down returns an empty result.  |
| `preset` | string |  | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds),…  |
| `extract` | string |  | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores.…  |
| `language` | string |  | Optional: the spoken language as an ISO code such as zh, yue (Cantonese), en, ja or ko; forms like zh-CN are read by their main tag. Leave it out or pass auto to detect it.  |

## Details

This endpoint returns spoken-word transcripts, language identification, and timestamped speech segments for Bilibili videos. Provide a Bilibili video URL or BV ID, along with an optional part identifier (cid) or language code. The service transcribes audio speech directly, excluding on-screen text or existing platform subtitles.

### Use cases

- Locate specific quotes across video segments using start and end timestamps.
- Generate text summaries and key takeaways from educational videos or reviews.
- Extract specific structured data points from spoken video dialogue.
- Index spoken dialogue from Bilibili videos for search and retrieval engines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.bilibili.com/video/BV11K421t7Xg"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Bilibili video link such as https://www.bilibili.com/video/<BV ID>, an av link, or the BV ID itself. A video that does not exist or was taken down returns an empty result. |
| `cid` | string | No | Optional: the numeric ID of the part, the cid of a video_parts row; the first part when left out. |
| `extract` | string | No | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores. Values come back in the row's postprocess.result.fields; a field the transcript doesn't mention is null. Costs an extra $0.004 per transcript ($4 per 1,000), charged only when the step succeeds, not when it fails, every field is null, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass extract or preset, not both. |
| `language` | string | No | Optional: the spoken language as an ISO code such as zh, yue (Cantonese), en, ja or ko; forms like zh-CN are read by their main tag. Leave it out or pass auto to detect it. |
| `preset` | string | No | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds), selling_points (products mentioned, with their selling points, price or offer, and call to action) or chapters (chapters with start time, title and summary). summary, quotes and selling_points cost an extra $0.002 per transcript ($2 per 1,000); chapters costs an extra $0.004 ($4 per 1,000). The extra is charged only when the step succeeds, not when it fails, finds nothing, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass preset or extract, not both. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "transcript",
  "platform": "bilibili",
  "results": {
    "aid": "1701134811",
    "cid": "1455442450",
    "duration_sec": 60.975,
    "duration_seconds": 60.975,
    "has_transcript": true,
    "id": "BV11K421t7Xg",
    "is_mixed_language": false,
    "language": "zh",
    "language_confidence": 0.9985,
    "languages": {
      "zh": 1
    },
    "platform": "bilibili",
    "segment_count": 31,
    "segments": [
      {
        "end": 0.96,
        "language": "zh",
        "start": 0,
        "text": "在这一分钟里"
      }
    ],
    "text": "在这一分钟里\n你的身体正在做些什么\n你的心脏会跳动70次\n奋出约5.7升血液\n你的血液在体内9.6万公里的血管里\n刚完成一次长跑循环\n你的肺部将进行16次呼吸\n吸入7-8升空气\n同时也呼出0.6升二氧化碳\n你的骨骼将产生1.5一个血红细胞\n为你全身输送氧气\n每个细胞中都会发生约600万个化学反应\n将有4100万个...",
    "text_source": "speech",
    "url": "https://www.bilibili.com/video/BV11K421t7Xg"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The Bilibili BV identifier for the video. |
| `results.cid` | The specific part identifier for multi-part videos. |
| `results.duration_seconds` | The total duration of the video part in seconds. |
| `results.has_transcript` | Indicates whether the video contains detected speech. |
| `results.language` | The primary language code detected or specified for the speech. |
| `results.text` | The complete transcribed text from the video audio. |
| `results.segments[].start` | The start time of the speech segment in seconds. |
| `results.segments[].end` | The end time of the speech segment in seconds. |
| `results.segments[].text` | The transcribed text content for the specific segment. |

### Notes

- Accepts standard Bilibili video URLs, av links, or standalone BV IDs.
- Video parts longer than 30 minutes are not supported.
- Videos that do not exist or were taken down return an empty result.
- Only spoken dialogue is transcribed; on-screen captions and subtitles are ignored.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/transcript.json`](../../../catalog/models/bilibili/transcript.json) · Store page: https://www.sandbase.ai/model/bilibili/transcript
