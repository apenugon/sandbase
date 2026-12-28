# Threads Bulk User Profiles API: pricing, parameters and code examples

`threads/profiles-batch` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fprofiles-batch#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get profile metadata, follower metrics, and topic tags for multiple Threads accounts at once using an array of usernames or profile URLs.

## Pricing

- Depends on parameters (`params.usernames`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.usernames ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fprofiles-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fprofiles-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/profiles-batch", "usernames": ["zuck", "mosseri", "instagram"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/profiles-batch', {'usernames': ['zuck', 'mosseri', 'instagram']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/profiles-batch", {
  "usernames": [
    "zuck",
    "mosseri",
    "instagram"
  ]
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
	result, err := c.Run(ctx, "threads/profiles-batch", sandbase.Params{
		"usernames": []any{"zuck", "mosseri", "instagram"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/profiles-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `usernames` | array | yes | Threads accounts for profiles_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is a username (a leading @ is dropped) or a profile link such as…  |

## Details

This endpoint returns public profile information for multiple Threads accounts in a single request. Provide an array of up to 20 usernames or profile links to look up details such as follower counts, bios, verification status, and view metrics. Results also include high-resolution avatar image links and community topic tags.

### Use cases

- Analyze follower counts and recent profile view metrics across a list of target creators.
- Enrich user directories with verified status, external links, and bio descriptions from Threads.
- Inspect community topics and interest tags associated with specific brand profiles.
- Audit account privacy settings and fediverse compatibility across multiple handles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/profiles-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"usernames": ["zuck", "mosseri", "instagram"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `usernames` | array<string> | Yes | Threads accounts for profiles_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is a username (a leading @ is dropped) or a profile link such as https://www.threads.com/@mosseri. List each account once; a different capitalization is still the same account. A request with an unrecognized entry, a duplicate or more than 20 entries is rejected with a 422. Billed per account; accounts not found are listed in missed. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profiles_batch",
  "count": 3,
  "platform": "threads",
  "results": [
    {
      "avatar_hd_url": "https://scontent-lax7-1.cdninstagram.com/v/t51.82787-19/825322135_17989325280103224_1252773933700107438_n.jpg?stp=dst-jpg_s640x640_tt6&_nc_cat=107&_nc_map=ur...",
      "avatar_url": "https://scontent-lax7-1.cdninstagram.com/v/t51.82787-19/825322135_17989325280103224_1252773933700107438_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=107&_nc_map=ur...",
      "bio": "Mostly superintelligence and MMA takes",
      "display_name": "Mark Zuckerberg",
      "follower_count": 6510279,
      "input": "zuck",
      "is_fediverse_enabled": true,
      "is_private": false,
      "is_verified": true,
      "platform": "threads",
      "public_view_count": 17792266,
      "public_view_count_end": "2026-12-26",
      "public_view_count_start": "2026-11-27",
      "topics": [
        "aithreads"
      ],
      "topics_detail": [
        {
          "display_name": "AI Threads",
          "id": "18399895213044171",
          "is_community": true,
          "name": "aithreads"
        }
      ],
      "url": "https://www.threads.com/@zuck",
      "user_id": "63055343223",
      "username": "zuck"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].username` | The account handle on Threads. |
| `results[].display_name` | The public display name shown on the user profile. |
| `results[].follower_count` | The total number of followers the account has. |
| `results[].bio` | The biography text displayed on the user profile. |
| `results[].is_verified` | Indicates whether the account has a verified status badge. |
| `results[].public_view_count` | The number of public profile views accumulated during the reporting period. |
| `results[].topics_detail[].name` | The standardized tag name for an associated profile topic. |
| `results[].avatar_hd_url` | The direct link to the high-resolution profile picture. |

### Notes

- Input accepts up to 20 accounts as an array of strings; comma-separated strings, duplicates, or unrecognized entries cause a 422 error.
- Each entry can be a username (leading @ symbols are ignored) or a full profile link.
- The limit parameter controls the maximum number of profile records returned in the response.

### Pricing

$0.001 per item in `usernames`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/profiles-batch.json`](../../../catalog/models/threads/profiles-batch.json) · Store page: https://www.sandbase.ai/model/threads/profiles-batch
