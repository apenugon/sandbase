# Mastodon Server Custom Emojis API: pricing, parameters and code examples

`mastodon/custom-emojis` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fcustom-emojis#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List custom emojis available on a specified Mastodon server along with their categories, image links, and shortcodes. Results can be filtered by server domain, category name, or shortcode keywords.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fcustom-emojis#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fcustom-emojis#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/custom-emojis"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/custom-emojis', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/custom-emojis", {});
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
	result, err := c.Run(ctx, "mastodon/custom-emojis", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/custom-emojis` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Part of the emoji's shortcode; leave it out for all.  |
| `category` | string |  | Only one category of emoji, by its exact name in the category field; leave it out for all.  |
| `instance` | string |  | Mastodon server that answers, such as mastodon.social (default) or hachyderm.io.  |

## Details

This endpoint returns the custom emoji directory for a designated Mastodon instance. Requests accept an optional server hostname, exact category name, and shortcode substring to narrow down results. Each record includes image URLs for static and animated versions, display rank, and picker visibility.

### Use cases

- Populate an emoji selection menu inside a custom Mastodon client application.
- Inspect and catalog custom emoji sets across different community servers.
- Resolve custom shortcodes into image links when rendering exported posts.
- Search an instance for specific reaction icons by shortcode keyword.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/custom-emojis" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only one category of emoji, by its exact name in the category field; leave it out for all. |
| `instance` | string | No | Mastodon server that answers, such as mastodon.social (default) or hachyderm.io. |
| `keyword` | string | No | Part of the emoji's shortcode; leave it out for all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "custom_emojis",
  "count": 120,
  "platform": "mastodon",
  "results": [
    {
      "category": "Cats",
      "instance": "mastodon.social",
      "is_visible_in_picker": true,
      "platform": "mastodon",
      "rank": 1,
      "shortcode": "aaaa",
      "static_url": "https://files.mastodon.social/custom_emojis/images/000/007/118/static/aaaa.png",
      "url": "https://files.mastodon.social/custom_emojis/images/000/007/118/original/aaaa.png"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of emojis returned in the response. |
| `results[].category` | Grouping label assigned to the emoji on the server. |
| `results[].instance` | Domain of the Mastodon server where the emoji is hosted. |
| `results[].is_visible_in_picker` | Flag indicating whether the emoji shows in client emoji pickers. |
| `results[].rank` | Sort position index of the emoji within its category. |
| `results[].shortcode` | Text string used to display the emoji in posts. |
| `results[].static_url` | Link to the static still preview image of the emoji. |
| `results[].url` | Link to the full, potentially animated image file. |

### Notes

- Defaults to mastodon.social if the instance parameter is omitted.
- Each call returns up to 200 emojis.
- The category parameter requires an exact name match, while keyword matches partial shortcodes.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/custom-emojis.json`](../../../catalog/models/mastodon/custom-emojis.json) · Store page: https://www.sandbase.ai/model/mastodon/custom-emojis
