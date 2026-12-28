# Roblox Creator Search API: pricing, parameters and code examples

`roblox/creator-search` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fcreator-search#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Find a Roblox creator, player or studio group by name to get its id for the creator function.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcreator-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcreator-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/creator-search", "query": "uplift games"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/creator-search', {'query': 'uplift games'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/creator-search", {
  "query": "uplift games"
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
	result, err := c.Run(ctx, "roblox/creator-search", sandbase.Params{
		"query": "uplift games",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/roblox/creator-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Defaults to user.  |
| `limit` | number |  | Results per page; defaults to 10.  |
| `query` | string | yes | Name or part of one.  |
| `cursor` | string |  | next_cursor from the previous page.  |

## Details

This API searches for Roblox users or groups matching a keyword query. It returns matching profiles along with their identifiers, display names, verification status, and group metadata when applicable. A search keyword is required, while entity type and pagination limits can be customized.

### Use cases

- Look up a player or studio by name to retrieve their Roblox ID for the [roblox/creator](/apis/roblox/creator) endpoint.
- Search for community groups to inspect member counts, descriptions, and creation dates.
- Verify whether a specific creator profile carries an official verified badge.
- Check historical usernames associated with a Roblox account using past name records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/creator-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "uplift games"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `limit` | number | No | Results per page; defaults to 10. |
| `query` | string | Yes | Name or part of one. |
| `type` | string | No | Defaults to user. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "has_more": true,
  "next_cursor": "eyJzdGFydEluZGV4IjoxMCwiZGlzY3JpbWluYXRvciI6ImtleXdvcmQ6dXBsaWZ0IGdhbWVzc2Vzc2lvbklkOiIsImNvdW50IjoxMH0KOGI5YzIyMTkwOTI5YWZhZjA3NGNiNTRjNGUyYTE5ZmFiNmY4ZTM2O...",
  "observed_at_ms": 1798333079620,
  "query": "uplift games",
  "records": [
    {
      "created": null,
      "description": null,
      "display_name": "Games",
      "id": 21557,
      "member_count": null,
      "name": "Games",
      "previous_names": [],
      "type": "user",
      "url": "https://www.roblox.com/users/21557/profile",
      "verified": false
    }
  ],
  "type": "user"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_more` | Boolean flag indicating whether additional pages of search results are available. |
| `next_cursor` | Opaque pagination token to pass into the cursor parameter of subsequent requests. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the search query was executed. |
| `records[].id` | Unique integer identifier for the Roblox user or group. |
| `records[].name` | The unique handle or username of the user, or the title of the group. |
| `records[].display_name` | Public display name configured for the user profile. |
| `records[].url` | Direct HTTPS URL to the profile or group page on Roblox. |
| `records[].verified` | Boolean indicating whether the entity possesses a verified badge. |
| `records[].previous_names` | List of prior usernames previously held by the user. |
| `type` | The entity category targeted by the search, typically "user" or group. |

### Notes

- Pagination is handled via the next_cursor response string, passed back into the cursor request parameter.
- The limit parameter controls result count per page, defaulting to 10 with a maximum of 100.
- Group-specific fields like member_count, description, and created evaluate to null when searching for users.
- Use the discovered record id with the [roblox/creator](/apis/roblox/creator) API to inspect full creator profiles and associated assets.
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/creator-search.json`](../../../catalog/models/roblox/creator-search.json) · Store page: https://www.sandbase.ai/model/roblox/creator-search
