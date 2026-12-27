# TikTok User Stories API: pricing, parameters and code examples

`tiktok/user-stories` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fuser-stories#inspect)

**Price:** about $0.0011 per call · **Modes:** sync

Get active public stories and engagement metrics for a TikTok user by handle.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0011**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/user-stories", "handle": "jasonderulo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/user-stories', {'handle': 'jasonderulo'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tiktok/user-stories", {
  "handle": "jasonderulo"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tiktok/user-stories", sandbase.Params{
	"handle": "jasonderulo",
})
```

Same call via the path form: `POST /v1/api/tiktok/user-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | TikTok username, without the @ (e.g. "jasonderulo").  |

## Details

Retrieve active public stories for a given TikTok user handle, including media links, timestamps, and engagement metrics. The endpoint requires a TikTok username string without the leading symbol. If the target user has no active stories or does not exist, the response indicates the missing status.

### Use cases

- Monitor recent media shared by brand partners to track active marketing campaigns.
- Archive ephemeral video and image links before they reach their expiration time.
- Track view and engagement counts on ephemeral posts for competitive intelligence.
- Verify whether a specific influencer currently has active stories before launching promotional outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/user-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "jasonderulo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | TikTok username, without the @ (e.g. "jasonderulo"). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": null,
  "found": false,
  "reason": "not_found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | Contains story details when present, or null if no active stories exist for the requested user. |
| `found` | Indicates whether stories or the requested user profile were located. |
| `reason` | Specifies the status code explaining why stories are missing, such as not_found. |

### Notes

- The handle parameter must be a TikTok username string provided without the leading @ symbol.
- Returns null for the data field and not_found for the reason field when the user has no active stories or does not exist.
- The endpoint does not use pagination parameters.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0011 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok/user-stories.json`](../../../catalog/models/tiktok/user-stories.json) · Store page: https://www.sandbase.ai/model/tiktok/user-stories
