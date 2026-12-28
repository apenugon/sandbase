# Hongguo Short Drama Performer Works API: pricing, parameters and code examples

`hongguo/performer-works` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fperformer-works#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List short drama series associated with a specific performer or director on Hongguo using their profile link or ID. Returns up to 70 series entries including titles, heat metrics, episode counts, completion status, and tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-works#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fperformer-works#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/performer-works", "url": "https://hongguoduanju.com/character/7410379519074260249"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/performer-works', {'url': 'https://hongguoduanju.com/character/7410379519074260249'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/performer-works", {
  "url": "https://hongguoduanju.com/character/7410379519074260249"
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
	result, err := c.Run(ctx, "hongguo/performer-works", sandbase.Params{
		"url": "https://hongguoduanju.com/character/7410379519074260249",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/performer-works` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The performer or director to read: the performer ID (a long digit string, the id of an entry in cast on series_detail) or a link such as https://hongguoduanju.com/character/7377326069864486169. Other forms are rejected.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves the filmography of a Hongguo performer or director, returning up to 70 short drama titles they appear in. It accepts a performer profile URL or ID and provides series metadata such as cover image links, descriptions, total episodes, and popularity scores. You can also specify an optional limit parameter to cap the number of returned entries.

### Use cases

- Compile the complete Hongguo acting or directing filmography for a specific talent.
- Track heat scores and popularity metrics across all productions featuring a given performer.
- Filter and analyze the genre tags and episode formats an actor most frequently appears in.
- Display recent short drama releases for a chosen director within an entertainment catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/performer-works" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/character/7410379519074260249"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The performer or director to read: the performer ID (a long digit string, the id of an entry in cast on series_detail) or a link such as https://hongguoduanju.com/character/7377326069864486169. Other forms are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "performer_works",
  "count": 69,
  "platform": "hongguo",
  "results": [
    {
      "collected_at": "2026-12-27T08:40:17+00:00",
      "cover_url": "https://p3-novel.byteimg.com/novel-pic/8dc13e3aeb1d92307f798ba37c2a6276~tplv-shrink:640:0.image",
      "created_at": "2025-10-28T07:49:43+00:00",
      "description": "百乐门舞后白蝶惨死密室，身旁符咒与彼岸花诡艳夺目。是自杀还是献祭？警察副局长靳砚卿力排众议，断定这是一场完美谋杀。街头神婆凌薇听闻案件细节，手中茶杯骤然碎裂——彼岸花、密室、符咒，竟与三年前姐姐的死亡现场一模一样。她伪装潜入现场，与靳砚卿狭路相逢。一个循科学追凶，一个借玄学探秘。当所有线索指向同一个目标时，他们发...",
      "episode_count": 58,
      "hot_score": 18624973,
      "hot_score_label": "1862万热度",
      "id": "7566176665785617470",
      "is_finished": true,
      "is_paid": false,
      "platform": "hongguo",
      "rank": 1,
      "status_label": "全58集",
      "tags": [
        "悬疑"
      ],
      "title": "沪上神探之彼岸花开",
      "url": "https://hongguoduanju.com/detail?series_id=7566176665785617470"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the endpoint action executed. |
| `count` | The total number of series returned in the results array. |
| `results[].id` | The unique numerical identifier of the drama series. |
| `results[].title` | The title of the short drama series. |
| `results[].cover_url` | The direct image link to the poster or cover of the series. |
| `results[].episode_count` | The total number of episodes in the series. |
| `results[].hot_score` | The exact numeric heat or popularity score assigned by the platform. |
| `results[].is_finished` | Whether the drama has concluded its release run or is ongoing. |
| `results[].tags[]` | Genre and thematic tags assigned to the series. |
| `results[].url` | The Hongguo web link to the drama series detail page. |

### Notes

- Accepts either a full character URL (such as https://hongguoduanju.com/character/7410379519074260249) or a raw numeric performer ID string.
- Returns up to 70 series in a single request without multi-page pagination.
- The optional limit parameter restricts the number of series returned in the results list but does not fetch additional records beyond the platform cap.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/performer-works.json`](../../../catalog/models/hongguo/performer-works.json) · Store page: https://www.sandbase.ai/model/hongguo/performer-works
