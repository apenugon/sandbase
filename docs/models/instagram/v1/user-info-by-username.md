# Instagram User Info by Username API: pricing, parameters and code examples

`instagram/v1/user-info-by-username` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv1%2Fuser-info-by-username#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Returns Instagram user profile details and related account information for a specified Instagram handle. Input a username to view public profile data.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv1%2Fuser-info-by-username) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv1%2Fuser-info-by-username)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv1%2Fuser-info-by-username#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv1%2Fuser-info-by-username#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v1/user-info-by-username", "username": "__whoisashii"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v1/user-info-by-username', {'username': '__whoisashii'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v1/user-info-by-username", {
  "username": "__whoisashii"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "instagram/v1/user-info-by-username", sandbase.Params{
		"username": "__whoisashii",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v1/user-info-by-username` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Instagram username  |

## Details

Get an Instagram profile by username in the format of Instagram's web profile API: bio, bio links, follower and following counts, post count, verification, privacy and business details.

### Use cases

- Enrich a list of usernames with audience size and bio.
- Read a business account's category and contact options.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v1/user-info-by-username" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "instagram"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Instagram username |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "user": {
      "id": "25025320",
      "username": "instagram",
      "full_name": "Instagram",
      "biography": "Discover what's new on Instagram 🔎✨",
      "is_private": false,
      "is_verified": true,
      "is_business_account": false,
      "category_name": null,
      "external_url": "http://help.instagram.com/",
      "edge_followed_by": {
        "count": 686358280
      },
      "edge_follow": {
        "count": 165
      },
      "edge_owner_to_timeline_media": {
        "count": 8634
      }
    }
  },
  "status": "ok"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.user.id / username / full_name` | Numeric ID, handle and display name. |
| `data.user.edge_followed_by.count / edge_follow.count` | Followers and accounts followed. |
| `data.user.edge_owner_to_timeline_media.count` | Number of posts. |
| `data.user.is_private / is_verified / is_business_account` | Account flags. |
| `data.user.bio_links` | Links in bio. |

### Notes

- Counts sit under `edge_*` keys, as in Instagram's web API. For flat `follower_count` fields use [Instagram User Info (v2)](/apis/instagram/v2/user-info).

### Pricing

$0.001 per successful call. Failed calls, including lookups whose target does not exist, are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Instagram Cities by Country](/apis/instagram/v1/cities): Returns a list of Instagram cities and regions for a specified country code.
- [Instagram Hashtag Posts (V1)](/apis/instagram/v1/hashtag-posts): Returns public Instagram posts associated with a specific hashtag.
- [Instagram Location Details (V1)](/apis/instagram/v1/location-info): Returns detailed metadata and profile information for a specified Instagram location using its unique identifier.

---
Machine-readable: [`catalog/models/instagram/v1/user-info-by-username.json`](../../../../catalog/models/instagram/v1/user-info-by-username.json) · Store page: https://www.sandbase.ai/model/instagram/v1/user-info-by-username
