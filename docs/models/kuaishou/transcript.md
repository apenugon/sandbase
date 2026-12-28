# Kuaishou Video Transcript API: pricing, parameters and code examples

`kuaishou/transcript` · data API · Kuaishou · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kuaishou.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kuaishou%2Ftranscript#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve spoken dialogue transcripts with timestamps and segment breakdowns from a Kuaishou video link. Optional parameters extract structured attributes or generate summaries, quotes, selling points, or chapters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Ftranscript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Ftranscript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kuaishou/transcript", "url": "https://www.kuaishou.com/short-video/5253167710900670377"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kuaishou/transcript', {'url': 'https://www.kuaishou.com/short-video/5253167710900670377'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kuaishou/transcript", {
  "url": "https://www.kuaishou.com/short-video/5253167710900670377"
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
	result, err := c.Run(ctx, "kuaishou/transcript", sandbase.Params{
		"url": "https://www.kuaishou.com/short-video/5253167710900670377",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kuaishou/transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The Kuaishou video: its link (https://www.kuaishou.com/short-video/<video ID>), a v.kuaishou.com short link, or the whole share text copied from the Kuaishou app (it only needs to contain the link).  |
| `preset` | string |  | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds),…  |
| `extract` | string |  | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores.…  |

## Details

This endpoint transcribes speech from Kuaishou short videos into full text and timestamped segments. It accepts standard video URLs, short links, or copied app share strings containing a valid link. You can also specify preset transformations or custom extraction rules to structure the transcribed dialogue.

### Use cases

- Index video dialogue to enable keyword search across short-form video libraries.
- Extract product mentions and selling points from influencer e-commerce videos.
- Generate timestamped subtitles and captions for video playback interfaces.
- Produce automatic summaries and chapter outlines from spoken content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kuaishou/transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.kuaishou.com/short-video/5253167710900670377"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The Kuaishou video: its link (https://www.kuaishou.com/short-video/<video ID>), a v.kuaishou.com short link, or the whole share text copied from the Kuaishou app (it only needs to contain the link). |
| `extract` | string | No | Pulls the fields you name out of the transcript: an array of 1 to 10 entries, each name or name: what to extract. Names must start with a lowercase letter and contain only lowercase letters, digits and underscores. Values come back in the row's postprocess.result.fields; a field the transcript doesn't mention is null. Costs an extra $0.004 per transcript ($4 per 1,000), charged only when the step succeeds, not when it fails, every field is null, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass extract or preset, not both. |
| `preset` | string | No | Runs one extra step on the transcript and puts the result in the row's postprocess object. Pick one of summary (a summary plus up to five key points), quotes (verbatim lines, each with its start time in seconds), selling_points (products mentioned, with their selling points, price or offer, and call to action) or chapters (chapters with start time, title and summary). summary, quotes and selling_points cost an extra $0.002 per transcript ($2 per 1,000); chapters costs an extra $0.004 ($4 per 1,000). The extra is charged only when the step succeeds, not when it fails, finds nothing, the transcript exceeds 20,000 characters, or your balance can't cover the extra. Either way, the transcript is returned and billed at its normal price. Pass preset or extract, not both. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "transcript",
  "platform": "kuaishou",
  "results": {
    "duration_sec": 81.731,
    "duration_seconds": 81.731,
    "has_transcript": true,
    "id": "5253167710900670377",
    "language": "zh",
    "platform": "kuaishou",
    "segment_count": 48,
    "segments": [
      {
        "end": 1.89,
        "start": 0.27,
        "text": "不会画眼影的姐妹啊"
      }
    ],
    "text": "不会画眼影的姐妹啊\n真的别再乱买眼影盘了\n你就选这种搭配好的四色眼影\n不用动脑配色省心太多了\n而且呀它是这种软糯的土豆泥质地\n上手就很好取粉\n你看底色细闪全都给你配齐了\n不飞粉不显脏\n一根手指随便涂抹两下\n就是一个氛围感满满的眼妆了\n像我们经常接送孩子\n上班赶时间的宝妈学生党\n你就买这一盘四色的\n可以画出来四种截...",
    "text_source": "speech",
    "url": "https://www.kuaishou.com/short-video/3x6z258cu6ppeq2"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.has_transcript` | Indicates whether spoken audio was detected and converted into text. |
| `results.text` | The complete transcribed text of the spoken dialogue in the video. |
| `results.language` | The detected language code of the spoken dialogue. |
| `results.duration_seconds` | The total video duration in seconds. |
| `results.segment_count` | The total number of timestamped speech segments returned. |
| `results.segments[].start` | The start timestamp of the speech segment in seconds. |
| `results.segments[].end` | The end timestamp of the speech segment in seconds. |
| `results.segments[].text` | The transcribed speech text corresponding to this specific segment. |
| `results.text_source` | The origin of the text, indicating it stems from spoken audio rather than on-screen captions. |

### Notes

- Accepts standard video URLs, v.kuaishou.com short links, or raw share text containing a link.
- Only spoken audio is transcribed; on-screen text and burned-in captions are omitted.
- Videos longer than 30 minutes are unsupported.
- Image posts, videos without spoken words, or unavailable videos yield empty results or set has_transcript to false.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kuaishou/transcript.json`](../../../catalog/models/kuaishou/transcript.json) · Store page: https://www.sandbase.ai/model/kuaishou/transcript
