# LinkedIn Post Transcript API: pricing, parameters and code examples

`linkedin/post-transcript` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/linkedin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Fpost-transcript#inspect)

**Price:** about $0.0012 per call · **Modes:** sync

Get the spoken transcript of a LinkedIn video post by URL.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fpost-transcript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fpost-transcript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/post-transcript", "url": "https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-forward-for-google-activity-7465082408409870337-4Pm-"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/post-transcript', {'url': 'https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-forward-for-google-activity-7465082408409870337-4Pm-'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/post-transcript", {
  "url": "https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-forward-for-google-activity-7465082408409870337-4Pm-"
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
	result, err := c.Run(ctx, "linkedin/post-transcript", sandbase.Params{
		"url": "https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-forward-for-google-activity-7465082408409870337-4Pm-",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/post-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The full URL of the LinkedIn post to get the video transcript from.  |

## Details

This API returns the spoken transcript of a LinkedIn video post. It needs the full URL of the post as the `url` input.

### Use cases

- Turn a LinkedIn video post into text so you can search or quote it.
- Feed the transcript of a company announcement video into a summarizer or classifier.
- Track what executives or brands say in LinkedIn videos without watching each one.
- Add captions or a text version of a LinkedIn video to a content archive.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/post-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-forward-for-google-activity-7465082408409870337-4Pm-"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The full URL of the LinkedIn post to get the video transcript from. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "transcript": "Hey, my name is Declan Jackson. I am a member of technical staff here at Artific…",
    "transcriptNotAvailable": false,
    "url": "https://www.linkedin.com/posts/artificial-analysis_gemini-35-flash-is-a-step-for…"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.transcript` | The spoken text of the video as one string. |
| `data.transcriptNotAvailable` | Boolean flag. It is `false` when a transcript came back. Check it before you use `data.transcript`. |
| `data.url` | The post URL the transcript belongs to. It matches the `url` you sent. |
| `found` | Boolean flag. It is `true` when the lookup found the post. |

### Notes

- Copy the `url` value from the post's address in LinkedIn, or from a post list API such as [LinkedIn Profile Posts (basic)](/apis/linkedin/profile-posts-thin) or [LinkedIn Company Posts](/apis/linkedin/company-posts).
- The `url` must point to a post that contains a video. Check `data.transcriptNotAvailable` to see if a transcript was returned.
- Call [LinkedIn Post](/apis/linkedin/post) to get the post text and other details for the same URL.

### Pricing

Billed at the actual cost of each call, about $0.0012 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/linkedin/post-transcript.json`](../../../catalog/models/linkedin/post-transcript.json) · Store page: https://www.sandbase.ai/model/linkedin/post-transcript
