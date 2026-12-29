# Bluesky Post Reposters API: pricing, parameters and code examples

`bluesky/post-reposts` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-reposts#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List accounts that reposted a specific Bluesky post using the post URL or URI. Returns profile details including handles, display names, bios, and avatars.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-reposts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-reposts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-reposts", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-reposts', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/post-reposts", {
  "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"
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
	result, err := c.Run(ctx, "bluesky/post-reposts", sandbase.Params{
		"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/post-reposts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI.  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint retrieves profiles of users who reposted a given Bluesky post. It requires a post web URL or AT protocol URI, with an optional pagination cursor for navigating through result pages. Returned records include account DIDs, handles, descriptions, and avatar links.

### Use cases

- Track audience amplification and identify influential accounts sharing specific posts.
- Monitor how announcements spread across user networks over time.
- Analyze sharing patterns to spot coordinated or automated account behavior.
- Compile lists of engaged accounts for community research and audience segmentation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-reposts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_N7gzrzS6i1yGkLIzLDQPbg",
    "users": [
      {
        "avatarUrl": "https://cdn.bsky.app/img/avatar/plain/did:plc:zzwq6jhjnv4irlwhl5okzdut/bafkreifn3aesdhttwbc2vbgalscracsdhryjzfsv5qopgwqmvcdb4ehlnq",
        "createdUtc": 1691078372,
        "description": "They/He | 30s | 🔞 (18+) | Furry\nExtremely part-time Let's Player. Canadian. Severely addicted to FFXIV (Hubris Tymbaent/Bozica Tirasch - Faerie, Aether)! Rod...",
        "displayName": "Hunter (XIV 7.x Spoilers)",
        "handle": "sykhotic.bsky.social",
        "id": "did:plc:zzwq6jhjnv4irlwhl5okzdut"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested post was located. |
| `data.nextCursor` | Pagination token used to fetch the next set of reposters. |
| `data.users[].id` | Decentralized identifier (DID) of the reposting account. |
| `data.users[].handle` | Bluesky handle of the reposting user. |
| `data.users[].displayName` | Profile display name set by the user. |
| `data.users[].description` | Profile biography text of the user. |
| `data.users[].avatarUrl` | Direct link to the user's avatar image. |
| `data.users[].createdUtc` | Unix timestamp in seconds indicating when the account was registered. |

### Notes

- Accepts standard Bluesky post URLs or at:// URIs in the url parameter.
- Pass the nextCursor value into the cursor parameter to retrieve subsequent pages.
- Omit the cursor parameter on the initial request to start from the beginning.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-reposts.json`](../../../catalog/models/bluesky/post-reposts.json) · Store page: https://www.sandbase.ai/model/bluesky/post-reposts
