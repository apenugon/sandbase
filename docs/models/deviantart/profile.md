# DeviantArt User Profile API: pricing, parameters and code examples

`deviantart/profile` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fprofile#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

Get public profile details for a DeviantArt artist using their username.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/profile", "username": "pixelbypixel"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/profile', {'username': 'pixelbypixel'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("deviantart/profile", {
  "username": "pixelbypixel"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "deviantart/profile", sandbase.Params{
	"username": "pixelbypixel",
})
```

Same call via the path form: `POST /v1/api/deviantart/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The DeviantArt artist username as it appears after deviantart.com/ in the profile URL, without an @ symbol, domain name, or path. gallery returns the artist's works and profile returns the artist's public profile.  |

## Details

This endpoint retrieves public profile information for a specified DeviantArt user. It returns account metadata including the user's avatar URL, display name, and canonical profile link. A valid artist username is required as input.

### Use cases

- Display artist avatars and profile links on an external portfolio aggregator.
- Verify the existence of a DeviantArt account during community onboarding.
- Index digital artist identities and profile URLs in an art directory.
- Retrieve current avatar image links for creator profile cards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pixelbypixel"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The DeviantArt artist username as it appears after deviantart.com/ in the profile URL, without an @ symbol, domain name, or path. gallery returns the artist's works and profile returns the artist's public profile. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "deviantart",
  "results": {
    "avatar_url": "https://a.deviantart.net/avatars/p/i/pixelbypixel.jpg?4",
    "display_name": "pixelbypixel",
    "platform": "deviantart",
    "url": "https://www.deviantart.com/pixelbypixel",
    "username": "pixelbypixel"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of profile operation executed. |
| `platform` | The platform queried, which is deviantart. |
| `results.avatar_url` | The direct web address of the user's avatar image. |
| `results.display_name` | The public display name set by the artist. |
| `results.platform` | The name of the platform associated with the profile results. |
| `results.url` | The full URL to the artist's DeviantArt profile page. |
| `results.username` | The unique DeviantArt account handle. |

### Notes

- Provide the username string without an @ symbol, domain name, or URL path prefixes.
- Certain fields such as display_name and bio may be missing depending on user profile configurations.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/profile.json`](../../../catalog/models/deviantart/profile.json) · Store page: https://www.sandbase.ai/model/deviantart/profile
