# Tumblr Blog Profile Details API: pricing, parameters and code examples

`tumblr/profile` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fprofile#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

Look up public profile metadata and blog information for a Tumblr username.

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
  -d '{"model": "tumblr/profile", "username": "staff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/profile', {'username': 'staff'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tumblr/profile", {
  "username": "staff"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tumblr/profile", sandbase.Params{
	"username": "staff",
})
```

Same call via the path form: `POST /v1/api/tumblr/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only.  |

## Details

This endpoint retrieves public blog information from Tumblr, including display names, blog URLs, and activity timestamps. It requires a Tumblr username or blog subdomain as input.

### Use cases

- Verify whether a specific Tumblr blog exists and retrieve its official display name.
- Check the most recent post timestamp to identify active blogs.
- Resolve a Tumblr username into its canonical blog web address.
- Ingest public Tumblr profile details into a creator analytics database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "staff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Blog short name or name.tumblr.com domain. Do not pass a full link containing https:// in this field; complete addresses belong in url. profile queries aggregate public blog data only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "tumblr",
  "results": {
    "display_name": "Tumblr Staff",
    "latest_post_at": "2026-11-12T18:58:29+00:00",
    "platform": "tumblr",
    "url": "https://staff.tumblr.com/",
    "username": "staff"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The query type executed by the platform. |
| `platform` | The social network queried for the request. |
| `results` | The container object holding the blog profile details. |
| `results.display_name` | The public title or display name of the blog. |
| `results.latest_post_at` | The ISO 8601 timestamp of the blog's most recent post. |
| `results.platform` | The platform name associated with the blog result. |
| `results.url` | The full web address of the Tumblr blog. |
| `results.username` | The short handle or subdomain of the blog. |

### Notes

- Pass only the blog short name or subdomain rather than a full address containing 'https://'.
- The endpoint returns data exclusively for public blogs.
- Timestamps use ISO 8601 format with UTC offset.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/profile.json`](../../../catalog/models/tumblr/profile.json) · Store page: https://www.sandbase.ai/model/tumblr/profile
