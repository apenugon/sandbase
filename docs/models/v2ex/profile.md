# V2EX Member Profile API: pricing, parameters and code examples

`v2ex/profile` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fprofile#inspect)

**Price:** from $0.009 per run, depending on parameters · **Modes:** sync

Look up public profile information for a V2EX member using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/profile", "username": "Livid"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/profile', {'username': 'Livid'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("v2ex/profile", {
  "username": "Livid"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "v2ex/profile", sandbase.Params{
	"username": "Livid",
})
```

Same call via the path form: `POST /v1/api/v2ex/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A V2EX username such as Livid, or a member link such as https://www.v2ex.com/member/Livid. Other forms are rejected.  |

## Details

This endpoint returns public profile data for a specific V2EX user, including their numeric member ID, avatar URL, registration timestamp, and self-described biography. It requires either a standalone username or a canonical member profile URL. Optional fields like location and connected social handles appear only when populated by the user.

### Use cases

- Verify the account registration date of a forum member before granting community access.
- Display V2EX member identity and avatar graphics in developer tools.
- Collect forum profile information to associate member handles with external developer directories.
- Inspect publicly listed personal links and bios for specific community contributors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "Livid"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A V2EX username such as Livid, or a member link such as https://www.v2ex.com/member/Livid. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "v2ex",
  "results": {
    "avatar_url": "https://cdn.v2ex.com/avatar/c4ca/4238/1_large.png?m=1794670949",
    "bio": "Remember the bigger green",
    "collected_at": "2026-12-27T08:46:54+00:00",
    "created_at": "2010-04-25T13:45:46+00:00",
    "platform": "v2ex",
    "url": "https://www.v2ex.com/u/Livid",
    "user_id": "1",
    "username": "Livid"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Type of query action executed by the endpoint. |
| `platform` | Name of the target platform. |
| `results.avatar_url` | Direct link to the member's avatar image. |
| `results.bio` | Personal description provided on the member's profile. |
| `results.collected_at` | Timestamp indicating when the profile information was retrieved. |
| `results.created_at` | Timestamp indicating when the account was registered. |
| `results.url` | Canonical web address for the user's profile page. |
| `results.user_id` | Unique numeric identifier assigned to the member. |
| `results.username` | Unique handle of the member. |

### Notes

- Accepts either a plain username or a member URL formatted as https://www.v2ex.com/member/{username}.
- Input strings that do not match a valid username or approved URL pattern are rejected.
- Optional attributes like external_url, github, twitter, and location are omitted when not filled in by the member.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/profile.json`](../../../catalog/models/v2ex/profile.json) · Store page: https://www.sandbase.ai/model/v2ex/profile
