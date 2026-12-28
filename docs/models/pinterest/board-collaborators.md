# Pinterest Board Collaborators API: pricing, parameters and code examples

`pinterest/board-collaborators` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-collaborators#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the collaborators of a Pinterest group board using its URL or path. Returns user profile details, follower counts, and verification statuses for each contributor.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-collaborators#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-collaborators#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-collaborators", "url": "https://www.pinterest.com/bradytolbert/ceiling-treatments/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-collaborators', {'url': 'https://www.pinterest.com/bradytolbert/ceiling-treatments/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-collaborators", {
  "url": "https://www.pinterest.com/bradytolbert/ceiling-treatments/"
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
	result, err := c.Run(ctx, "pinterest/board-collaborators", sandbase.Params{
		"url": "https://www.pinterest.com/bradytolbert/ceiling-treatments/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/board-collaborators` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. A board that is not a group board returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint retrieves user accounts that collaborate on a Pinterest group board. It requires a board URL or relative path and returns profile information including usernames, pin counts, and follower metrics. Single-user boards that are not group boards return an empty list.

### Use cases

- Identify influential creators co-managing shared niche boards.
- Map collaborative networks between Pinterest accounts and partner brands.
- Audit active contributors on company-owned group boards.
- Track roster changes across industry group boards over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-collaborators" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/bradytolbert/ceiling-treatments/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. A board that is not a group board returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_collaborators",
  "count": 1,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "pinterest",
  "results": [
    {
      "avatar_url": "https://i.pinimg.com/280x280_RS/91/f9/2b/91f92b4a680332582689ddc291763468.jpg",
      "board_count": 90,
      "collected_at": "2026-12-27T18:16:06+00:00",
      "follower_count": 532792,
      "is_private": false,
      "is_verified": true,
      "is_verified_merchant": false,
      "name": "Emily Henderson",
      "pin_count": 58087,
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/em_henderson/",
      "user_id": "66217194429612129",
      "username": "em_henderson"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].username` | The account handle of the collaborator. |
| `results[].user_id` | The unique numerical identifier for the collaborator's account. |
| `results[].name` | The public display name of the collaborator. |
| `results[].follower_count` | The total number of followers the collaborator has. |
| `results[].pin_count` | The total number of pins saved by the collaborator across all boards. |
| `results[].board_count` | The total number of boards belonging to the collaborator. |
| `results[].is_verified` | Indicates whether the collaborator possesses a verified Pinterest account. |
| `pagination.has_more` | Indicates whether more pages of collaborators exist. |
| `next_page_token` | The token to supply in the page_token field for fetching subsequent results. |

### Notes

- The url parameter accepts both full URLs and relative board paths.
- Standard non-group boards yield an empty results list.
- To retrieve subsequent pages, pass the next_page_token value into page_token while keeping the board URL unchanged.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-collaborators.json`](../../../catalog/models/pinterest/board-collaborators.json) · Store page: https://www.sandbase.ai/model/pinterest/board-collaborators
