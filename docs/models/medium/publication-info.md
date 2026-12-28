# Medium Publication Profile API: pricing, parameters and code examples

`medium/publication-info` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fpublication-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get profile and metadata for a Medium publication using its slug, URL, or custom domain. Returns details such as subscriber counts, taglines, URLs, and creator information.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/publication-info", "publication": "towards-data-science"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/publication-info', {'publication': 'towards-data-science'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/publication-info", {
  "publication": "towards-data-science"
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
	result, err := c.Run(ctx, "medium/publication-info", sandbase.Params{
		"publication": "towards-data-science",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/publication-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publication` | string | yes | A publication short name such as towards-data-science, its Medium link or its own domain.  |

## Details

This endpoint retrieves detailed profile data for a specific Medium publication. It requires a publication slug, custom domain, or full URL as input. The response includes audience numbers, description text, branding images, and account details for the owner.

### Use cases

- Monitor audience size and subscriber growth for specific industry publications.
- Fetch publication branding assets and summary text to display in reader applications.
- Identify the owner or primary manager account behind an outlet.
- Validate custom domains and resolve them to canonical Medium slugs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/publication-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication": "towards-data-science"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication` | string | Yes | A publication short name such as towards-data-science, its Medium link or its own domain. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication_info",
  "platform": "medium",
  "results": {
    "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/1*JEuS4KBdakUcjg9sC7Wo4A.png",
    "creator_id": "30a5af10d7d8",
    "creator_name": "TDS",
    "creator_username": "TDS_Placeholder",
    "id": "7f60cf5620c9",
    "name": "TDS Archive",
    "platform": "medium",
    "slug": "data-science",
    "subscriber_count": 827799,
    "tagline": "An archive of data science, data analytics, data…",
    "text": "An archive of data science, data analytics, data engineering, machine learning, and artificial intelligence writing from the former Towards Data Science Medi...",
    "url": "https://medium.com/data-science"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier for the publication. |
| `results.name` | Display name of the publication. |
| `results.slug` | URL slug associated with the publication. |
| `results.subscriber_count` | Total number of followers subscribed to the publication. |
| `results.tagline` | Short summary or subtitle displayed on the publication profile. |
| `results.text` | Extended description text describing the publication. |
| `results.creator_username` | Username of the account that manages or founded the publication. |
| `results.avatar_url` | Direct URL to the publication profile image. |
| `results.url` | Canonical web address of the publication. |

### Notes

- Accepts a publication short slug, a full Medium link, or a custom domain in the publication parameter.
- Articles and story feeds are not included in this endpoint response.
- Subscriber counts reflect the active count at the time of the request.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/publication-info.json`](../../../catalog/models/medium/publication-info.json) · Store page: https://www.sandbase.ai/model/medium/publication-info
