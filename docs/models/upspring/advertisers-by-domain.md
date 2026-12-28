# Upspring Advertisers by Domain API: pricing, parameters and code examples

`upspring/advertisers-by-domain` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upspring.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-by-domain#inspect)

**Price:** about $0.1 per call · **Modes:** sync

Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its spend and traffic scale tiers, their percentile ranks and grades per country.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fadvertisers-by-domain#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fadvertisers-by-domain#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<domain>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-by-domain", "domain": "<domain>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/advertisers-by-domain', {'domain': '<domain>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upspring/advertisers-by-domain", {
  "domain": "<domain>"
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
	result, err := c.Run(ctx, "upspring/advertisers-by-domain", sandbase.Params{
		"domain": "<domain>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upspring/advertisers-by-domain` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sync` | string |  | true (default) waits a few seconds for a brand Upspring has to fetch; false answers pending at once.  |
| `domain` | string | yes | Company domain or URL, for example mudwtr.com; normalized to the root domain.  |
| `country` | string |  | ISO country code, for example US or GB (UK reads as GB): match the domain in that market. Omit for all countries.  |
| `include` | string |  | ads also returns the advertiser's newest ads as ads (some may be raw while it refreshes).  |

## Details

The Upspring Advertisers by Domain API resolves a company's web domain into an advertiser brief containing spend, traffic scale tiers, percentile ranks, and market grades. It requires a domain name or URL in the request, with optional parameters to restrict lookups to a specific country or include recent ads. Requests return a status of ready, pending, or unavailable instead of returning a 404 error.

### Use cases

- Look up competitive advertising scale tiers and metrics using only a target company's homepage URL.
- Retrieve an advertiser's newest creative ad assets alongside domain-level performance ratings.
- Evaluate country-specific advertiser grades and ranks by supplying an ISO country code.
- Check whether an advertiser profile exists prior to requesting full analytics via [upspring/advertisers-brief](/apis/upspring/advertisers-brief).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/advertisers-by-domain" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "<domain>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | Company domain or URL, for example mudwtr.com; normalized to the root domain. |
| `sync` | string | No | true (default) waits a few seconds for a brand Upspring has to fetch; false answers pending at once. |
| `country` | string | No | ISO country code, for example US or GB (UK reads as GB): match the domain in that market. Omit for all countries. |
| `include` | string | No | ads also returns the advertiser's newest ads as ads (some may be raw while it refreshes). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "domain": "<domain>",
    "status": "unavailable"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | The root envelope containing the advertiser brief or resolution status. |
| `data.domain` | The normalized root domain string associated with the lookup request. |
| `data.status` | The processing status of the domain profile, taking the value ready, pending, or unavailable. |

### Notes

- The input `domain` is automatically normalized to the root domain, stripping subdirectories and protocol prefixes.
- Domains not recognized by the system return a status of `unavailable` rather than a 404 HTTP error.
- Setting `sync` to `false` causes immediate returns with a `pending` status and a `refetch_after` polling interval instead of waiting for live resolution.
- Detailed advertiser metrics match the schema provided by [upspring/advertisers-brief](/apis/upspring/advertisers-brief).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/advertisers-by-domain.json`](../../../catalog/models/upspring/advertisers-by-domain.json) · Store page: https://www.sandbase.ai/model/upspring/advertisers-by-domain
