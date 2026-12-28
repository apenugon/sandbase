# Odysee Live Channels API: pricing, parameters and code examples

`odysee/livestreams` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Flivestreams#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

List active live streams on Odysee sorted by current viewer count in descending order. Takes an optional page token to navigate additional pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Flivestreams#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Flivestreams#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/livestreams"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/livestreams', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/livestreams", {});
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
	result, err := c.Run(ctx, "odysee/livestreams", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/livestreams` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns channels currently broadcasting live on Odysee, ordered from most viewers to least. Each response delivers up to 20 streams with channel handles, viewer numbers, and direct stream links. An optional page token allows retrieval of subsequent pages.

### Use cases

- Track concurrent viewer counts across active Odysee broadcasts.
- Discover the most popular live streams on Odysee in real time.
- Extract direct HLS stream links for media playback.
- Monitor active broadcasts and identify when specific channels are live.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/livestreams" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "livestreams",
  "count": 20,
  "next_page_token": "pt1.5SARLG-d9sj12JIGDTTj7eedCe_CYYwTb5Lqdu6Y_J-T5-UmTpIRz8SyTmDkREJAlPjph8IyS--XRV20UvG9Pb_WCOagkeXj2ZBE5K1Xz-WSUETWY7x-dyJqUYEt7Bsg0CC9d472ef2oMRztWP7dE0PH-...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "b541d03b30c3fea017280d8ae1758a9f2035f44f",
      "channel_name": "@Blackpilled",
      "id": "da7c85ced06b27cbe1d7fa8a1c52b03a30b9eb3e",
      "is_protected": false,
      "platform": "odysee",
      "rank": 1,
      "started_at": "2026-12-27T06:01:58+00:00",
      "stream_url": "https://cloud.odysee.live/content/b541d03b30c3fea017280d8ae1758a9f2035f44f/master.m3u8",
      "url": "https://odysee.com/@Blackpilled:b/INSOMNIA-STREAM--SNOWMANNING-EDITION:d",
      "viewer_count": 58
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Pagination token to pass into subsequent calls to fetch the next set of results. |
| `results[].channel_id` | Unique identifier of the channel hosting the live stream. |
| `results[].channel_name` | Channel handle or name of the broadcaster. |
| `results[].rank` | Position of the stream in the viewer count ranking. |
| `results[].started_at` | Timestamp showing when the live broadcast began. |
| `results[].stream_url` | Direct HLS manifest URL for the live video feed. |
| `results[].url` | Web address of the live stream on the Odysee website. |
| `results[].viewer_count` | Current number of concurrent viewers on the stream. |

### Notes

- Omit page_token on the initial request, then pass the previous next_page_token value to fetch following pages.
- Each page contains up to 20 live streams ordered by viewer count.
- The final page of results will not include a next_page_token.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/livestreams.json`](../../../catalog/models/odysee/livestreams.json) · Store page: https://www.sandbase.ai/model/odysee/livestreams
