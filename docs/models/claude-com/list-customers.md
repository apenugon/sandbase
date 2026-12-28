# Claude.com List Customers API: pricing, parameters and code examples

`claude-com/list-customers` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/claude.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=claude-com%2Flist-customers#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To find which companies use Claude for an industry, product or region (case studies), then read a story with get_page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=claude-com%2Flist-customers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=claude-com%2Flist-customers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/list-customers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/list-customers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("claude-com/list-customers", {});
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
	result, err := c.Run(ctx, "claude-com/list-customers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/claude-com/list-customers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive text in the customer name, headline or slug.  |
| `limit` | number |  | Rows to return, 1-300. Defaults to 25.  |
| `offset` | number |  | Rows to skip. Defaults to 0.  |
| `region` | string |  | Region slug or name, e.g. `europe`, `north-america`, `asia-pacific`.  |
| `partner` | string |  | Partner slug or name, e.g. `amazon-web-service` or `AWS`.  |
| `product` | string |  | Product slug or name, e.g. `claude-code` or `Claude Platform`.  |
| `industry` | string |  | Industry slug or name, e.g. `financial-services`.  |
| `company_size` | string |  | `startup`, `small`, `medium` or `large`.  |

## Details

This API retrieves customer case studies published on claude.com, ordered from newest to oldest. It allows filtering by customer name, keyword, industry, product, company size, region, and partner, while supporting standard limit and offset pagination.

### Use cases

- Find case studies detailing how financial services firms implement Claude.
- Identify customers using specific tools like Claude Code or the Claude Platform.
- Filter customer implementations by company size or geographic region.
- Collect story URLs to fetch full case study articles using the [claude-com/get-page](/apis/claude-com/get-page) endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/list-customers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_size` | string | No | `startup`, `small`, `medium` or `large`. |
| `industry` | string | No | Industry slug or name, e.g. `financial-services`. |
| `limit` | number | No | Rows to return, 1-300. Defaults to 25. |
| `offset` | number | No | Rows to skip. Defaults to 0. |
| `partner` | string | No | Partner slug or name, e.g. `amazon-web-service` or `AWS`. |
| `product` | string | No | Product slug or name, e.g. `claude-code` or `Claude Platform`. |
| `q` | string | No | Case-insensitive text in the customer name, headline or slug. |
| `region` | string | No | Region slug or name, e.g. `europe`, `north-america`, `asia-pacific`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_size": null,
  "count": 25,
  "facets": {
    "company_size": [
      {
        "name": "Large",
        "slug": "large"
      }
    ],
    "industry": [
      {
        "name": "Automotive",
        "slug": "automotive"
      }
    ],
    "partner": [
      {
        "name": "AWS",
        "slug": "amazon-web-service"
      }
    ],
    "product": [
      {
        "name": "Claude Agent SDK",
        "slug": "claude-agent-sdk"
      }
    ],
    "region": [
      {
        "name": "Africa",
        "slug": "africa"
      }
    ]
  },
  "industry": null,
  "observed_at_ms": 1797167760690,
  "offset": 0,
  "partner": null,
  "product": null,
  "q": null,
  "region": null,
  "results": [
    {
      "company_size": {
        "name": "Medium",
        "slug": "medium"
      },
      "date": "2026-12-10",
      "industries": [
        {
          "name": "Software",
          "slug": "software"
        }
      ],
      "name": "Netomi",
      "partner": null,
      "products": [
        {
          "name": "Claude Platform",
          "slug": "claude-developer-platform"
        }
      ],
      "region": {
        "name": "North America",
        "slug": "north-america"
      },
      "slug": "netomi",
      "title": "A conversation with Puneet Mehta and Justin Wexler about how Netomi is enabling the agentic web with Claude",
      "url": "https://claude.com/customers/netomi"
    }
  ],
  "source_url": "https://claude.com/customers",
  "total": 301,
  "total_stories": 301
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of customer case studies returned in the current page. |
| `total` | The total number of customer case studies matching the filter criteria. |
| `facets` | An object containing available filter options and their slugs for company size, industry, partner, product, and region. |
| `results[].name` | The official name of the featured customer company. |
| `results[].title` | The headline title of the customer story. |
| `results[].date` | The publication date of the story in YYYY-MM-DD format. |
| `results[].url` | The canonical URL to the complete customer story on claude.com. |
| `results[].company_size.slug` | The size classification slug of the customer company, such as small, medium, or large. |
| `results[].products[].name` | The display name of the Claude product featured in the case study. |
| `results[].partner.name` | The name of the implementation or technology partner involved, or null if none. |

### Notes

- Filters such as `industry`, `product`, `partner`, and `region` accept either human-readable names or their canonical slugs as defined in the `facets` object.
- Pagination uses `limit` (between 1 and 300, default 25) and `offset` (default 0).
- Use the full story link found in `results[].url` with [claude-com/get-page](/apis/claude-com/get-page) to retrieve the complete case study text.
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/list-customers.json`](../../../catalog/models/claude-com/list-customers.json) · Store page: https://www.sandbase.ai/model/claude-com/list-customers
