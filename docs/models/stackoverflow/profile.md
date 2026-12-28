# Stack Overflow User Profile API: pricing, parameters and code examples

`stackoverflow/profile` · data API · Stack Overflow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stack-overflow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stackoverflow%2Fprofile#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get public profile details for a Stack Overflow or Stack Exchange user using their account ID or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stackoverflow%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stackoverflow/profile", "user_id": "22656"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stackoverflow/profile', {'user_id': '22656'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stackoverflow/profile", {
  "user_id": "22656"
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
	result, err := c.Run(ctx, "stackoverflow/profile", sandbase.Params{
		"user_id": "22656",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stackoverflow/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different…  |
| `user_id` | string | yes | A user number such as 22656, or a profile link such as https://stackoverflow.com/users/22656. Other forms are rejected.  |

## Details

This API returns public account metrics and profile details for an individual user on Stack Overflow or related Stack Exchange networks. It requires a numeric user identifier or full profile link, and optionally accepts a specific community site name. Returned data includes reputation scores, badge counts, registration dates, and optional biographical links.

### Use cases

- Verify developer credentials by evaluating reputation scores and badge totals during technical hiring.
- Display live community achievements and answer statistics on developer portfolio pages.
- Monitor reputation milestones and badge growth across engineering teams.
- Enrich internal user directories with linked Stack Overflow profile data and avatar images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stackoverflow/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "22656"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | A user number such as 22656, or a profile link such as https://stackoverflow.com/users/22656. Other forms are rejected. |
| `site` | string | No | The Stack Exchange site's short name, such as stackoverflow, serverfault, superuser, math or askubuntu; stackoverflow when left out. When url or user_id is a link to another site, that site is used, and a different site is rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "stackoverflow",
  "results": {
    "accept_rate": 86,
    "avatar_url": "https://www.gravatar.com/avatar/6d8ebb117e8d83d74ea95fbdd0f87e13?s=256&d=identicon&r=PG",
    "bronze_badge_count": 9366,
    "collected_at": "2026-12-27T08:45:28+00:00",
    "created_at": "2008-09-26T12:05:05+00:00",
    "display_name": "Jon Skeet",
    "external_url": "http://csharpindepth.com",
    "gold_badge_count": 895,
    "location": "Reading, United Kingdom",
    "platform": "stackoverflow",
    "reputation": 1530968,
    "silver_badge_count": 9327,
    "updated_at": "2026-12-26T21:35:14+00:00",
    "url": "https://stackoverflow.com/users/22656/jon-skeet",
    "user_id": "22656"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.display_name` | The public username shown on the profile. |
| `results.reputation` | The total community reputation points earned by the account. |
| `results.gold_badge_count` | The number of gold badges awarded to the user. |
| `results.silver_badge_count` | The number of silver badges awarded to the user. |
| `results.bronze_badge_count` | The number of bronze badges awarded to the user. |
| `results.avatar_url` | The direct image URL for the user profile picture. |
| `results.created_at` | The timestamp when the account was first registered. |
| `results.location` | The geographic location provided by the user, if available. |
| `results.accept_rate` | The percentage of asked questions with an accepted answer, when visible on the profile. |

### Notes

- The user_id parameter accepts either a numeric user ID or a full profile link.
- The site parameter defaults to stackoverflow but accepts other network sites like serverfault, superuser, or askubuntu.
- Passing a profile link from one site while specifying a different site parameter causes an error.
- Optional fields such as location, external_url, and accept_rate are omitted if not set on the profile.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stackoverflow/profile.json`](../../../catalog/models/stackoverflow/profile.json) · Store page: https://www.sandbase.ai/model/stackoverflow/profile
