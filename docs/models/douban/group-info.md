# Douban Group Details API: pricing, parameters and code examples

`douban/group-info` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-info#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve public profile information, community metrics, and metadata for a Douban group using its numeric ID or web URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fgroup-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/group-info", "group_id": "692275"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/group-info', {'group_id': '692275'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/group-info", {
  "group_id": "692275"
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
	result, err := c.Run(ctx, "douban/group-info", sandbase.Params{
		"group_id": "692275",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/group-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `group_id` | string | yes | A Douban group: its numeric ID (692275 in douban.com/group/692275) or the group link https://www.douban.com/group/692275/. Other forms are rejected.  |

## Details

This endpoint returns detailed profile data for a specific Douban group, including its title, rules, tags, and member statistics. It requires either the numeric group ID or the full group link as input. Callers receive structured details about the community's size, discussion volume, and public configuration.

### Use cases

- Track community growth metrics such as member counts and post totals over time.
- Inspect group rules and descriptions to classify Douban community topics.
- Retrieve community branding assets including slogans, avatars, and custom member titles.
- Map topic networks across Douban using assigned group tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/group-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_id": "692275"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_id` | string | Yes | A Douban group: its numeric ID (692275 in douban.com/group/692275) or the group link https://www.douban.com/group/692275/. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group_info",
  "platform": "douban",
  "results": {
    "avatar_url": "https://img3.doubanio.com/view/group/medium/public/fba9d0e979eecd2.jpg",
    "collected_at": "2026-12-27T18:13:51+00:00",
    "created_at": "2020-05-07T02:31:32+00:00",
    "description": "简称：村组。\n\n我们喜欢村庄\n\n村庄是距离大自然最近的定居栖息地\n\n咱们村组的气质，就是自然生长，淳朴淡泊\n\n……\n\n⚠️ 禁止租赁交友征询等各类广告帖。一律删。\n\n⚠️ 村组崇尚简约清静，不轻易加诸繁多村规，高度依靠自觉。\n\n广大村民请以分享村庄见闻感思为要，切莫私事扰众。\n\n⚠️ 活动申请：okfire@qq...",
    "id": "692275",
    "member_count": 92105,
    "member_name": "村里的",
    "name": "村庄爱好者",
    "platform": "douban",
    "post_count": 7515,
    "slogan": "村庄永不遥远",
    "tags": [
      "村景"
    ],
    "url": "https://www.douban.com/group/692275/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the Douban group. |
| `results.name` | Display title of the group. |
| `results.description` | Full text of the group's profile description and community rules. |
| `results.member_count` | Total number of users belonging to the group. |
| `results.post_count` | Total number of discussion threads recorded in the group. |
| `results.member_name` | Custom title assigned to group members by the community. |
| `results.slogan` | Community motto or tagline displayed on the profile. |
| `results.tags[]` | Classification tag associated with the group. |
| `results.created_at` | Timestamp marking when the group was initially established. |

### Notes

- The group_id parameter accepts either the numeric ID string or the full URL path.
- Unrecognized URL variations and malformed identifiers return an error.
- Timestamps are returned in ISO 8601 UTC format.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/group-info.json`](../../../catalog/models/douban/group-info.json) · Store page: https://www.sandbase.ai/model/douban/group-info
