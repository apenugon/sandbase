# Particle Companies External Links API: pricing, parameters and code examples

`particle/companies-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fcompanies-external-links#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to get a company's handles, domain, CIK or ticker.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fcompanies-external-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fcompanies-external-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-external-links", "id": "nvidia.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-external-links', {'id': 'nvidia.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/companies-external-links", {
  "id": "nvidia.com"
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
	result, err := c.Run(ctx, "particle/companies-external-links", sandbase.Params{
		"id": "nvidia.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/companies-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Companies External Links API returns known external profiles, platform accounts, and registry identifiers for a target company. It requires a company domain, slug, or ID, with optional pagination controls.

### Use cases

- Retrieve SEC CIK numbers and regulatory filing links for a public company.
- Resolve official corporate social media profiles and LinkedIn handles from a website domain.
- Map corporate entities to external knowledge bases like Wikidata.
- Enrich internal company directory records with canonical website URLs and platform handles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "identifier": "nvidia.com",
      "platform": {
        "display_name": "Website Domain",
        "name": "domain",
        "type": "website"
      },
      "url": "https://nvidia.com"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of external links, profile handles, and system identifiers associated with the company. |
| `data[].identifier` | The platform-specific account handle, domain string, or registry code. |
| `data[].platform` | Metadata detailing the external platform, service, or registry. |
| `data[].platform.display_name` | Human-readable label for the platform or identifier type. |
| `data[].platform.name` | Machine-readable string identifier for the platform. |
| `data[].platform.type` | Category of the link or platform, such as website, social_profile, or other. |
| `data[].url` | Direct URL pointing to the external company profile, domain, or registry record. |
| `has_more` | Boolean flag indicating whether additional records exist beyond the current response. |

### Notes

- The id field accepts a company domain (like nvidia.com), slug (like nvidia), or internal identifier.
- Omitting the limit parameter returns all known links; when paginating, pass the cursor string from the previous response along with the original filters.
- To perform the reverse lookup from an external identifier or handle to a company record, use [particle/entities-lookup](/apis/particle/entities-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-external-links.json`](../../../catalog/models/particle/companies-external-links.json) · Store page: https://www.sandbase.ai/model/particle/companies-external-links
