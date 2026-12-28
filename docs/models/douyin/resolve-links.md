# Douyin Link Recognition API: pricing, parameters and code examples

`douyin/resolve-links` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fresolve-links#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Extract and identify Douyin resource IDs, URLs, and entity types from raw text strings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fresolve-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fresolve-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/resolve-links", "text": "https://www.douyin.com/video/7539330955225484584"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/resolve-links', {'text': 'https://www.douyin.com/video/7539330955225484584'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/resolve-links", {
  "text": "https://www.douyin.com/video/7539330955225484584"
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
	result, err := c.Run(ctx, "douyin/resolve-links", sandbase.Params{
		"text": "https://www.douyin.com/video/7539330955225484584",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/resolve-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string | yes | A piece of text, such as a whole share text, in which resolve_links looks for Douyin video, user, music, collection and live-room links and IDs.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint extracts Douyin entity references from arbitrary input text, such as mobile share snippets or plain URLs. It returns matched resource identifiers, standardized URLs, and categories such as videos, users, music, collections, or live rooms. A text string is required, alongside an optional result limit.

### Use cases

- Parse copied mobile share text to isolate the underlying video identifier.
- Detect and categorize Douyin links found inside chat messages or forum comments.
- Convert unformatted user input into clean resource URLs prior to fetching metadata.
- Validate whether an arbitrary string contains Douyin user or live-room references.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/resolve-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "https://www.douyin.com/video/7539330955225484584"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `text` | string | Yes | A piece of text, such as a whole share text, in which resolve_links looks for Douyin video, user, music, collection and live-room links and IDs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "resolve_links",
  "count": 1,
  "platform": "douyin",
  "results": [
    {
      "id_created_at": "2025-08-16T23:34:39+00:00",
      "match_type": "link",
      "matched_text": "https://www.douyin.com/video/7539330955225484584",
      "needs_expansion": false,
      "platform": "douyin",
      "resource_id": "7539330955225484584",
      "resource_type": "video",
      "url": "https://www.douyin.com/video/7539330955225484584"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed operation. |
| `count` | Total number of recognized matches returned. |
| `platform` | Platform targeted by the link recognition process. |
| `results[].match_type` | Pattern used for recognition, such as direct link matching. |
| `results[].matched_text` | Original segment of input text that produced the match. |
| `results[].resource_id` | Unique numerical identifier of the detected resource. |
| `results[].resource_type` | Classification of the entity, such as video, user, music, or live-room. |
| `results[].url` | Canonical web address pointing to the identified resource. |

### Notes

- The text parameter accepts full mobile share messages as well as standalone URLs.
- The limit parameter must be an integer of 1 or greater and caps the number of parsed items returned.
- If no supported Douyin links or IDs are present in the text, the results array is empty and count is 0.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/resolve-links.json`](../../../catalog/models/douyin/resolve-links.json) · Store page: https://www.sandbase.ai/model/douyin/resolve-links
