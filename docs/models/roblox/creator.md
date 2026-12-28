# Roblox Creator API: pricing, parameters and code examples

`roblox/creator` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fcreator#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Who is behind a Roblox game or studio: a creator's or group's profile, member count, and the list of experiences they published with live player counts and visits.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcreator#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcreator#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/creator", "group_id": 295182}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/creator', {'group_id': 295182})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/creator", {
  "group_id": 295182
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
	result, err := c.Run(ctx, "roblox/creator", sandbase.Params{
		"group_id": 295182,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/roblox/creator` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Profile or community link (roblox.com/users/1/profile, roblox.com/communities/295182). Pass exactly one of user_id, group_id, username or url.  |
| `limit` | number |  | Experiences per page; defaults to 10.  |
| `cursor` | string |  | next_cursor from the previous page.  |
| `user_id` | number |  | User id.  |
| `group_id` | number |  | Group (community) id, as in roblox.com/communities/<id>.  |
| `username` | string |  | Roblox username such as builderman.  |

## Details

The Roblox Creator API retrieves public profile details and published experiences for a specific user or group. It accepts an identifier via a user ID, group ID, username, or profile URL. The response includes creator metadata, member counts, ownership details, and paginated game metrics such as active players and visits.

### Use cases

- Identify the studio or individual user behind a specific Roblox experience.
- Monitor active player counts and total visits across all games published by a developer.
- Track community size and membership distributions across group roles for Roblox studios.
- Verify whether a creator account holds an official verified badge on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/creator" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_id": 295182}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `group_id` | number | No | Group (community) id, as in roblox.com/communities/<id>. |
| `limit` | number | No | Experiences per page; defaults to 10. |
| `url` | string | No | Profile or community link (roblox.com/users/1/profile, roblox.com/communities/295182). Pass exactly one of user_id, group_id, username or url. |
| `user_id` | number | No | User id. |
| `username` | string | No | Roblox username such as builderman. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "banned": false,
  "created": null,
  "description": "Welcome to Uplift Games, the studio behind Adopt Me!",
  "display_name": null,
  "experiences": [
    {
      "created": "2024-10-28T18:40:53.83Z",
      "favorites": 825,
      "genre": "All",
      "name": "r0",
      "playing": 0,
      "root_place_id": 94821415554462,
      "universe_id": 6731755890,
      "updated": "2026-12-24T15:42:36.57Z",
      "url": "https://www.roblox.com/games/94821415554462",
      "visits": 106347
    }
  ],
  "has_more": false,
  "id": 295182,
  "member_count": 15054088,
  "name": "Uplift Games",
  "next_cursor": null,
  "observed_at_ms": 1798333080056,
  "owner": {
    "user_id": 13953438,
    "username": "NewFissy"
  },
  "roles": [
    {
      "id": 1680415,
      "member_count": 0,
      "name": "Guest",
      "rank": 0
    }
  ],
  "type": "group",
  "url": "https://www.roblox.com/communities/295182",
  "verified": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `type` | Indicates whether the entity is an individual user or a group. |
| `verified` | Boolean indicating whether the creator has an official Roblox verified badge. |
| `member_count` | Total number of members belonging to the group, or null for individual users. |
| `owner.username` | The Roblox username of the user who owns the group. |
| `roles[].member_count` | Number of group members assigned to a specific role tier. |
| `experiences[].universe_id` | Unique numeric identifier for the experience's overarching universe. |
| `experiences[].playing` | Number of users actively playing the experience at the time of observation. |
| `experiences[].visits` | Total cumulative player visits recorded for the experience. |
| `observed_at_ms` | Timestamp in Unix milliseconds indicating when the creator data was recorded. |

### Notes

- Pass exactly one identifier: `user_id`, `group_id`, `username`, or `url`.
- Experiences are paginated; pass the string returned in `next_cursor` into the `cursor` parameter for the next page.
- Page sizes can be configured via `limit` to 10, 25, or 50 items per request, defaulting to 10.
- To look up detailed information on a single game found in the list, query [roblox/experience](/apis/roblox/experience).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/creator.json`](../../../catalog/models/roblox/creator.json) · Store page: https://www.sandbase.ai/model/roblox/creator
