# Behance Profile Details API: pricing, parameters and code examples

`behance/profile` · data API · Behance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/behance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=behance%2Fprofile#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

Look up Behance user profile information using an account handle. Returns public account metadata and profile attributes for the matching user.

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
  -d '{"model": "behance/profile", "username": "adobe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('behance/profile', {'username': 'adobe'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("behance/profile", {
  "username": "adobe"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "behance/profile", sandbase.Params{
	"username": "adobe",
})
```

Same call via the path form: `POST /v1/api/behance/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Behance username extracted from the profile URL path, excluding @ symbols, slashes, or domain names (for example, <username> in behance.net/<username>). The profile action searches this string and returns…  |

## Details

Retrieve Behance profile information by providing a username. The endpoint searches the handle and returns matching account data and public metrics. Certain optional fields such as occupation, banner URL, following count, web links, and work positions may be absent from the results.

### Use cases

- Verify the identity and profile existence of a designer before collaboration.
- Ingest portfolio metadata into a talent discovery and evaluation index.
- Display public Behance artist statistics and details within an internal dashboard.
- Cross-reference design portfolio handles to enrich professional profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/behance/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "adobe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Behance username extracted from the profile URL path, excluding @ symbols, slashes, or domain names (for example, <username> in behance.net/<username>). The profile action searches this string and returns the first matching profile result; verify the returned username to confirm account ownership. |

### Notes

- Supply the username extracted from the profile URL path without '@' symbols, slashes, or domain prefixes.
- The search returns the first matching profile, so verify the returned handle to confirm account ownership.
- Fields such as occupation, banner_url, following_count, created_at, web_links, and work_positions are omitted on most requests.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/behance/profile.json`](../../../catalog/models/behance/profile.json) · Store page: https://www.sandbase.ai/model/behance/profile
