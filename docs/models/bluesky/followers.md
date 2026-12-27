# Bluesky Account Followers API: pricing, parameters and code examples

`bluesky/followers` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Ffollowers#inspect)

**Price:** about $0.00197 per call · **Modes:** sync

List the accounts following a Bluesky user in reverse chronological order using their handle, DID, or profile URL.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00197**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/followers", "handle": "bsky.app"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/followers', {'handle': 'bsky.app'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bluesky/followers", {
  "handle": "bsky.app"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bluesky/followers", sandbase.Params{
	"handle": "bsky.app",
})
```

Same call via the path form: `POST /v1/api/bluesky/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |
| `handle` | string | yes | Bluesky handle, e.g. "bsky.app" or "jay.bsky.team", with or without the @, a DID, or a bsky.app profile link.  |

## Details

This endpoint retrieves the accounts that follow a specified Bluesky user, ordered from newest to oldest. It requires an account identifier such as a handle, DID, or profile URL. It also accepts pagination cursors to navigate through multi-page follower lists.

### Use cases

- Audit audience growth and track recent follower additions for an organization's profile.
- Analyze network graphs and community overlap across related Bluesky accounts.
- Identify high-profile accounts that follow a target user.
- Export follower lists for external community management tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "bsky.app"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Bluesky handle, e.g. "bsky.app" or "jay.bsky.team", with or without the @, a DID, or a bsky.app profile link. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_tKzQ0P-eEFPYvnSrcadxPQ",
    "users": [
      {
        "avatarUrl": "https://cdn.bsky.app/img/avatar/plain/did:plc:sdo6kumfbnroeho6zllkzc2z/bafkreidlettqkts2ru3b7wscewep5mbkxjfppdrqbhyfgcqgbrk2zdfrvi",
        "createdUtc": 1766405883,
        "description": null,
        "displayName": "Dev Test Account",
        "handle": "handle.invalid",
        "id": "did:plc:sdo6kumfbnroeho6zllkzc2z"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested target account exists. |
| `data.nextCursor` | Pagination token to pass into subsequent requests for the next page of results. |
| `data.users[].id` | Decentralized identifier (DID) uniquely identifying the follower. |
| `data.users[].handle` | Bluesky handle of the follower. |
| `data.users[].displayName` | Visible display name set on the follower's profile. |
| `data.users[].description` | Profile bio text of the follower, or null if not set. |
| `data.users[].avatarUrl` | Direct URL to the follower's profile image, or null if absent. |
| `data.users[].createdUtc` | Unix timestamp in seconds when the follower account was registered. |

### Notes

- Accepts a handle with or without the leading '@', a DID, or a full bsky.app profile URL.
- Pagination uses opaque tokens; provide the 'nextCursor' value as the 'cursor' parameter on subsequent requests.
- The 'found' property indicates whether the queried profile was located.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00197 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/followers.json`](../../../catalog/models/bluesky/followers.json) · Store page: https://www.sandbase.ai/model/bluesky/followers
