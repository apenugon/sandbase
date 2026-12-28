# TikTok Content Translation API: pricing, parameters and code examples

`tiktok/app-v3/content-translate` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fapp-v3%2Fcontent-translate#inspect)

**Price:** $0.001 per call · **Modes:** sync

Translates provided text content into a designated target language. Accepts source text up to 5000 characters and returns the corresponding translated text string.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fcontent-translate#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fcontent-translate#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/app-v3/content-translate"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/app-v3/content-translate', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/app-v3/content-translate", {});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tiktok/app-v3/content-translate", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/app-v3/content-translate` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trg_lang` | string |  | Target language default `"zh-Hans"` |
| `src_content` | string |  | Source content, that is, the content that needs to be translated, the length does not exceed 5000 characters, if it exceeds 5000 characters, only the first 5000 characters will be translated. default `"Hello, welcome!"` |

## Details

Translates a block of text into a target language and returns the translated string. Send the text in `src_content` and the target language code in `trg_lang`. Text over 5000 characters is cut to the first 5000 before translation.

### Use cases

- Translate a TikTok video caption into your own language before you review it.
- Convert comments from a video into one language so you can compare them.
- Localize a short marketing message into the language of a target audience.
- Translate hashtag or bio text collected from other TikTok APIs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/app-v3/content-translate" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `src_content` | string | No | Source content, that is, the content that needs to be translated, the length does not exceed 5000 characters, if it exceeds 5000 characters, only the first 5000 characters will be translated. |
| `trg_lang` | string | No | Target language |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "extra": {
    "fatal_item_ids": [],
    "logid": "20261103074351BB9CC598720C27019497",
    "now": 1793691831000
  },
  "log_pb": {
    "impr_id": "20261103074351BB9CC598720C27019497"
  },
  "status_code": 0,
  "status_msg": "",
  "translated_content_list": [
    {
      "translated_content": "您好，欢迎！",
      "variant": "default"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `translated_content_list` | List of translation results. The sample response holds one item. |
| `translated_content_list[].translated_content` | The translated text. In the sample, the default English greeting comes back as a Chinese string, because `trg_lang` defaults to `zh-Hans`. |
| `translated_content_list[].variant` | Label for the kind of translation returned. The sample value is `default`. |
| `status_code` | Result code of the call. `0` appears in the sample response, which is a successful call. |
| `status_msg` | Status message text. It is an empty string in the sample. |
| `extra.logid / log_pb.impr_id` | Request identifiers. Both hold the same value in the sample. Keep them if you need to reference a specific call. |
| `extra.now` | Timestamp for the response, shown as a 13-digit number. |

### Notes

- `trg_lang` defaults to `zh-Hans`. Pass a different language code to change the target language.
- Both parameters are optional. If you send nothing, the API translates its default sample text to `zh-Hans`.
- Read the translation from `translated_content_list[0].translated_content`.
- To get text to translate, fetch captions or comments first, for example with [TikTok Video Details](/apis/tiktok/app-v3/one-video) or [TikTok Video Comments (App V3)](/apis/tiktok/app-v3/video-comments).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok LIVE Status](/apis/tiktok/app-v3/check-live-room-online): Check whether a TikTok LIVE room is currently live by room ID.
- [TikTok Room Online Status Batch](/apis/tiktok/app-v3/check-live-room-online-batch): Returns the online availability status for multiple TikTok broadcast rooms in a single request.
- [TikTok Creator Search Insights](/apis/tiktok/app-v3/creator-search-insights): Get TikTok Creator Search Insights: trending search queries with popularity scores, trend history and video counts, including content-gap topics, by category a…

---
Machine-readable: [`catalog/models/tiktok/app-v3/content-translate.json`](../../../../catalog/models/tiktok/app-v3/content-translate.json) · Store page: https://www.sandbase.ai/model/tiktok/app-v3/content-translate
