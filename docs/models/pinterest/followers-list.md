# Pinterest User Followers API: pricing, parameters and code examples

`pinterest/followers-list` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ffollowers-list#inspect)

**Price:** $0.071749 per run in this example (actual price may vary) · **Modes:** sync

List followers of a specific Pinterest account using their username. Returns profile details, follower counts, and verification status for each follower.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.071749 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.071749)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffollowers-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffollowers-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/followers-list", "username": "pinterest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/followers-list', {'username': 'pinterest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/followers-list", {
  "username": "pinterest"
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
	result, err := c.Run(ctx, "pinterest/followers-list", sandbase.Params{
		"username": "pinterest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/followers-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The Pinterest username whose followers you want, with or without a leading @.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the same username. The first page has about 10 followers and later pages about 25; each page counts as…  |

## Details

This endpoint returns a paginated list of followers for any public Pinterest profile. It requires a Pinterest username and accepts an optional page token to retrieve subsequent results. Each follower entry includes profile links, display names, IDs, and follower statistics.

### Use cases

- Analyze audience demographics and follower quality for specific Pinterest creators.
- Audit verified accounts following competitor profiles on Pinterest.
- Export user handles and profile URLs for influencer outreach research.
- Track audience composition by inspecting followers of target brands.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/followers-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pinterest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The Pinterest username whose followers you want, with or without a leading @. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the same username. The first page has about 10 followers and later pages about 25; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers_list",
  "count": 10,
  "next_page_token": "pt1.zS_RC2ZK0Kiyevy5ygzrjSMshEL53jNRQkcOZGH5THwLrI733u0kFxFfibYgTZWtlIVdbzlWogjie--dF1ivNNNnBhAyjhh6aQNamHEwGIBFiNqcp77hXtn2vKpWNs4EmAJkFU8JNxEbaqFfmfuK16FOD...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "avatar_url": "https://i.pinimg.com/280x280_RS/e4/fa/77/e4fa77e0f4c335e0ada1321d2a6ccc06.jpg",
      "collected_at": "2026-12-27T18:15:06+00:00",
      "follower_count": 6,
      "is_private": false,
      "is_verified": false,
      "name": "YuliaAlpha",
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/yuliyaalpha/",
      "user_id": "997617892365288452",
      "username": "yuliyaalpha"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of follower profiles returned in the current response. |
| `next_page_token` | The pagination token required to retrieve the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of followers are available. |
| `results[].username` | The Pinterest handle of the follower. |
| `results[].user_id` | The unique numerical identifier for the follower account. |
| `results[].name` | The public display name of the follower. |
| `results[].follower_count` | The total number of followers belonging to the returned user. |
| `results[].is_verified` | Indicates whether the follower account has a verified badge. |
| `results[].avatar_url` | The direct URL to the follower's profile image. |

### Notes

- The username parameter accepts handles with or without a leading '@' symbol.
- Omit page_token on the first call, then pass back next_page_token unchanged to fetch subsequent records.
- The first page returns approximately 10 followers, while subsequent pages return about 25.

### Pricing

$0.071749 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/followers-list.json`](../../../catalog/models/pinterest/followers-list.json) · Store page: https://www.sandbase.ai/model/pinterest/followers-list
