# DOI Registration Agencies API: pricing, parameters and code examples

`doi/registration-agencies` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/doi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=doi%2Fregistration-agencies#inspect)

**Price:** about $0.01 per call · **Modes:** sync

List the agencies that issue DOIs and where to find them.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=doi%2Fregistration-agencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=doi%2Fregistration-agencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/registration-agencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/registration-agencies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("doi/registration-agencies", {});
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
	result, err := c.Run(ctx, "doi/registration-agencies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/doi/registration-agencies` with the body above minus `model`.

## Details

This API returns the DOI Foundation's directory of official DOI Registration Agencies, including their names, websites, and descriptions. It requires no input parameters or request body to fetch the complete listing.

### Use cases

- Displaying a directory of authorized DOI Registration Agencies in an academic publishing dashboard.
- Selecting appropriate registration services based on geographic focus or operational domain.
- Auditing external links and profiles for authorized DOI assignment bodies.
- Presenting users with official service websites when they need to register new DOIs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/registration-agencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agencies": [
    {
      "description": "Airiti DOI is a Taiwan-based registration agency operated by Airiti, which is a service provider deeply involved in the scholarly community of the Chinese-sp...",
      "name": "Airiti DOI",
      "website": "http://www.airiti.com/en/page_doi.html"
    }
  ],
  "count": 12,
  "observed_at_ms": 1797150538315,
  "source_url": "https://www.doi.org/the-community/existing-registration-agencies/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `agencies` | List of official DOI registration agencies. |
| `agencies[].name` | The official name of the DOI registration agency. |
| `agencies[].description` | A summary of the agency's background, regional focus, and registration services. |
| `agencies[].website` | The official web URL of the registration agency. |
| `count` | The total number of registration agencies returned in the directory. |
| `observed_at_ms` | The timestamp when the agency directory data was captured, measured in Unix epoch milliseconds. |
| `source_url` | The webpage URL from which the registration agency list was extracted. |

### Notes

- This endpoint accepts an empty JSON object with no required query parameters or body payloads.
- The full list of agencies is returned in a single response without pagination.
- To resolve a specific DOI or find which agency manages a given DOI prefix, use [doi/resolve](/apis/doi/resolve) or [doi/registration-agency](/apis/doi/registration-agency).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/registration-agencies.json`](../../../catalog/models/doi/registration-agencies.json) · Store page: https://www.sandbase.ai/model/doi/registration-agencies
