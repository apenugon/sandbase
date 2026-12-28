# JustWatch Providers API: pricing, parameters and code examples

`justwatch/providers` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/justwatch.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=justwatch%2Fproviders#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To pick provider short names for browse_titles and new_titles, or to list a country's streaming services.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=justwatch%2Fproviders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=justwatch%2Fproviders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/providers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/providers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("justwatch/providers", {});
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
	result, err := c.Run(ctx, "justwatch/providers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/justwatch/providers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `has_titles` | boolean |  | true keeps only providers that currently carry titles in the country.  |
| `include_addons` | boolean |  | true also lists add-on channels (Amazon/Apple channels) as top-level providers.  |
| `monetization_type` | string |  | Keep only providers offering this monetization type.  |

## Details

This API returns the streaming providers tracked by JustWatch for a given country, including their short codes, package IDs, branding icons, monetization types, and bundled add-on channels. It accepts optional filter parameters such as country code, active title presence, and monetization model.

### Use cases

- Retrieve provider short names and package IDs to filter catalog queries in related endpoints.
- Display available streaming platforms for a specific country along with their official logos and names.
- Identify third-party add-on channels bundled under umbrella services like Amazon Prime Video.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/providers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `has_titles` | boolean | No | true keeps only providers that currently carry titles in the country. |
| `include_addons` | boolean | No | true also lists add-on channels (Amazon/Apple channels) as top-level providers. |
| `monetization_type` | string | No | Keep only providers offering this monetization type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 353,
  "country": "US",
  "observed_at_ms": 1797167835279,
  "providers": [
    {
      "addons": [],
      "clear_name": "Netflix",
      "has_titles": true,
      "icon_url": "https://images.justwatch.com/icon/207360008/s100/netflix.jpeg",
      "monetization_types": [
        "FLATRATE"
      ],
      "package_id": 8,
      "short_name": "nfx",
      "slug": "netflix",
      "technical_name": "netflix"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of streaming providers returned in the response. |
| `country` | The two-letter ISO 3166-1 alpha-2 country code applied to the catalog query. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the provider data was recorded. |
| `providers[].package_id` | Unique integer identifier for the provider package. |
| `providers[].clear_name` | Common human-readable display name of the streaming platform. |
| `providers[].short_name` | Short alphanumeric code used to filter providers in title queries. |
| `providers[].icon_url` | Direct URL to the provider's square icon image. |
| `providers[].addons[].clear_name` | Display name of a channel or service available as an add-on within the parent provider. |

### Notes

- The country input parameter must be formatted as an uppercase two-letter ISO 3166-1 alpha-2 string, such as US or DE.
- Provider short_name values obtained here are used to filter provider catalogs in [justwatch/browse-titles](/apis/justwatch/browse-titles) and [justwatch/new-titles](/apis/justwatch/new-titles).
- Setting include_addons to true elevates bundled channel subscriptions into top-level items in the providers array.
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/providers.json`](../../../catalog/models/justwatch/providers.json) · Store page: https://www.sandbase.ai/model/justwatch/providers
