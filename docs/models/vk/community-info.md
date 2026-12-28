# VK Community Details API: pricing, parameters and code examples

`vk/community-info` · data API · VK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vk%2Fcommunity-info#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile data for a VK community using its numeric identifier or standard URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fcommunity-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fcommunity-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vk/community-info", "community_id": "22822305"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vk/community-info', {'community_id': '22822305'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vk/community-info", {
  "community_id": "22822305"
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
	result, err := c.Run(ctx, "vk/community-info", sandbase.Params{
		"community_id": "22822305",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vk/community-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `community_id` | string | yes | A public VK community: its number such as 22822305, the forms club22822305 or public22822305, or a link such as https://vk.com/club22822305. Short names like vk.com/durov cannot be turned into a number and are rejected.  |

## Details

This endpoint returns public metadata for a VK group or page, including its title, description, subscriber count, avatar image, and banner cover. It requires a community identifier supplied as a raw number, a prefixed ID, or a direct link.

### Use cases

- Track subscriber counts and audience growth for target VK communities over time.
- Retrieve current branding images and text descriptions for automated competitor audits.
- Verify community URLs and basic metadata before running influencer marketing campaigns.
- Populate internal social media dashboards with verified community names and logos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vk/community-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community_id": "22822305"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `community_id` | string | Yes | A public VK community: its number such as 22822305, the forms club22822305 or public22822305, or a link such as https://vk.com/club22822305. Short names like vk.com/durov cannot be turned into a number and are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_info",
  "platform": "vk",
  "results": {
    "avatar_url": "https://sun1-89.vkuserphoto.ru/s/v1/ig2/Dk9tQsSZqsasorJVrYsoLMOU3kX1wJQcK2xgJN3AHczKN9ZrmehWiyLdKkMBFRvZZCMIASm9jptRSEP3eQZsPX9-.jpg?quality=95&crop=0,0,2560...",
    "collected_at": "2026-12-27T08:47:00+00:00",
    "cover_url": "https://sun1-57.vkuserphoto.ru/impf/ITpC0NGRJQfrO2LP_dFtVMfDvhT37w_jxv6oTQ/sv99SUQmQvg.jpg?size=911x364&quality=95&crop=0,0,2560,1024&sign=3d853e6ecf18e8ff35...",
    "description": "Социальная сеть",
    "id": "22822305",
    "name": "ВКонтакте",
    "platform": "vk",
    "subscriber_count": 14210937,
    "url": "https://vk.com/club22822305"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the VK community. |
| `results.name` | The official display name of the community. |
| `results.description` | The text biography or description found on the community profile. |
| `results.subscriber_count` | The total number of users subscribed to the community. |
| `results.url` | The canonical URL pointing to the community page. |
| `results.avatar_url` | Direct link to the community profile picture. |
| `results.cover_url` | Direct link to the community header cover banner. |
| `results.collected_at` | ISO timestamp indicating when the platform data was extracted. |

### Notes

- Accepts raw numbers, prefixed formats like club22822305 or public22822305, and full web links.
- Custom short names or text slugs such as vk.com/durov are rejected by the system.
- Only public communities are supported; private or restricted groups return no data.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vk/community-info.json`](../../../catalog/models/vk/community-info.json) · Store page: https://www.sandbase.ai/model/vk/community-info
