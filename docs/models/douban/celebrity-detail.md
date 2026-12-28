# Douban Celebrity Profile API: pricing, parameters and code examples

`douban/celebrity-detail` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fcelebrity-detail#inspect)

**Price:** $0.005396 per run in this example (actual price may vary) · **Modes:** sync

Get profile details for a Douban film celebrity using their numeric ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fcelebrity-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fcelebrity-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/celebrity-detail", "url": "1054521"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/celebrity-detail', {'url': '1054521'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/celebrity-detail", {
  "url": "1054521"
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
	result, err := c.Run(ctx, "douban/celebrity-detail", sandbase.Params{
		"url": "1054521",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/celebrity-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The celebrity: a celebrity link (https://movie.douban.com/celebrity/1054521/ or https://www.douban.com/personage/27260288) or the numeric celebrity ID. Other forms are rejected.  |

## Details

This endpoint returns public biographical details for actors, directors, and film crew listed on Douban. It requires a Douban celebrity URL, personage URL, or numeric celebrity ID. Returned data includes names, biography, birth information, avatar image links, and follower counts.

### Use cases

- Enriching film database records with actor and director biographical metadata.
- Verifying bilingual names and standardized Latin spellings for cast members.
- Tracking celebrity popularity metrics using Douban follower counts.
- Displaying cast profile cards with headshots and birthplaces in media applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/celebrity-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1054521"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The celebrity: a celebrity link (https://movie.douban.com/celebrity/1054521/ or https://www.douban.com/personage/27260288) or the numeric celebrity ID. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "celebrity_detail",
  "platform": "douban",
  "results": {
    "avatar_url": "https://img9.doubanio.com/view/celebrity/l/public/p17525.jpg",
    "bio": "演员 导演 制片人 / 肖申克的救赎 一九四二 黑水",
    "birth_date": "1958年10月16日",
    "birth_place": "美国,加利福尼亚州,西科维纳",
    "collected_at": "2026-12-27T18:13:57+00:00",
    "follower_count": 27651,
    "gender": "男",
    "id": "27260288",
    "latin_name": "Tim Robbins",
    "name": "蒂姆·罗宾斯",
    "platform": "douban",
    "url": "https://www.douban.com/personage/27260288"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Primary display name of the celebrity in Chinese. |
| `results.latin_name` | Romanized or Latin script name of the celebrity. |
| `results.id` | Douban personage identifier. |
| `results.avatar_url` | Direct link to the celebrity profile image. |
| `results.bio` | Summary text covering professions and notable film titles. |
| `results.birth_date` | Birth date as displayed on the profile page. |
| `results.birth_place` | Birth location as displayed on the profile page. |
| `results.gender` | Gender listed on the profile. |
| `results.follower_count` | Total number of users following the celebrity on Douban. |
| `results.url` | Canonical web URL for the personage page on Douban. |

### Notes

- Accepts standard movie.douban.com/celebrity/<id>/ links, douban.com/personage/<id> links, or bare numeric IDs.
- Unsupported URL structures or non-numeric identifiers outside these formats fail validation.
- Biographical fields such as birth date and place retain the raw string formatting from the source page.

### Pricing

$0.005396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/celebrity-detail.json`](../../../catalog/models/douban/celebrity-detail.json) · Store page: https://www.sandbase.ai/model/douban/celebrity-detail
