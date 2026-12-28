# Particle People External Links API: pricing, parameters and code examples

`particle/people-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpeople-external-links#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to get a person's LinkedIn or social handles.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpeople-external-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpeople-external-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-external-links", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-external-links', {'id': 'ryan-day'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/people-external-links", {
  "id": "ryan-day"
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
	result, err := c.Run(ctx, "particle/people-external-links", sandbase.Params{
		"id": "ryan-day",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/people-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle People External Links API returns third-party profile links and account identifiers for a specified person, covering platforms like LinkedIn, Wikipedia, and social media. Requests require the person's slug, knowledge-graph entity slug, or encoded person ID, with optional pagination parameters. If no limit is set, the endpoint returns all known external links.

### Use cases

- Find a podcast guest's official LinkedIn profile or X handle for pre-interview research.
- Enrich an internal CRM or executive contact database with verified social media profile URLs.
- Display active social media links on a public profile page for a podcast host or speaker.
- Verify the digital footprint and platform handles associated with a knowledge-graph entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "identifier": "day.ryan",
      "platform": {
        "display_name": "Instagram",
        "name": "instagram",
        "type": "social_profile"
      },
      "url": "https://www.instagram.com/day.ryan/"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | An array of external profile records associated with the specified person. |
| `data[].identifier` | The platform-specific account handle or path fragment identifying the person. |
| `data[].platform` | An object describing the external service or platform hosting the profile. |
| `data[].platform.display_name` | The human-readable label for the platform, such as 'LinkedIn' or 'X (Twitter)'. |
| `data[].platform.name` | The machine-readable identifier for the platform, formatted as lowercase text. |
| `data[].platform.type` | The category classification of the external profile, such as 'social_profile'. |
| `data[].url` | The complete, direct HTTPS URL leading to the person's third-party profile. |
| `has_more` | A boolean indicating whether additional external link records exist beyond the current page. |

### Notes

- Identify target people using their recommended person slug, knowledge-graph entity slug, or encoded ID.
- Pagination is managed via `limit` and an opaque `cursor` string; omit `limit` to retrieve all external links in one call.
- To resolve a specific social handle back to a person entity, query [particle/entities-lookup](/apis/particle/entities-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-external-links.json`](../../../catalog/models/particle/people-external-links.json) · Store page: https://www.sandbase.ai/model/particle/people-external-links
