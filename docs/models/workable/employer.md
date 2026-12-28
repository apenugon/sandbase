# Workable Employer API: pricing, parameters and code examples

`workable/employer` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/workable.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=workable%2Femployer#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=workable%2Femployer#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=workable%2Femployer#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer", "account": "blueground"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer', {'account': 'blueground'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("workable/employer", {
  "account": "blueground"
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
	result, err := c.Run(ctx, "workable/employer", sandbase.Params{
		"account": "blueground",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/workable/employer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `account` | string |  | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |

## Details

Returns profile metadata and available career filter options for an employer on Workable. It provides the employer's company description, active job count, and lists of valid departments, locations, work types, and workplace arrangements. Requests require either an account slug or a Workable careers URL.

### Use cases

- Discover valid department, location, and workplace values to filter listings in [workable/employer-jobs](/apis/workable/employer-jobs).
- Resolve a Workable careers page URL into a canonical account slug and company name.
- Track an employer's total volume of active job postings over time.
- Extract a company's HTML description and career site URL for employment directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"account": "blueground"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "account": "blueground",
  "careers_url": "https://apply.workable.com/blueground/",
  "departments": [
    {
      "id": 435335,
      "job_count": 3,
      "name": "City Core",
      "parent_id": null
    }
  ],
  "description_html": "<p><strong>Blueground</strong> is a global proptech company that is reinventing the way people live!</p>\n<p>With its curated network of thousands of quality,...",
  "job_count": 3,
  "locations": [
    {
      "city": "Vienna",
      "country": "Austria",
      "country_code": "AT",
      "display": "Austria, Vienna, Vienna",
      "region": "Vienna"
    }
  ],
  "name": "Blueground",
  "observed_at_ms": 1797262436789,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "workplaces": [
    "on_site"
  ],
  "worktypes": [
    "full"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `account` | The unique account slug identifying the employer on Workable. |
| `name` | The public display name of the employer. |
| `description_html` | Company overview and about text formatted as HTML. |
| `job_count` | The total number of currently active, published job listings. |
| `departments[].name` | The name of a department that has active job listings. |
| `locations[].country_code` | Two-letter ISO country code for an available job location. |
| `locations[].city` | City name for an available job location. |
| `workplaces[]` | Workplace arrangements currently offered by the employer, such as on_site or remote. |
| `worktypes[]` | Employment type classifications used by the employer, such as full. |
| `observed_at_ms` | Unix timestamp in milliseconds when the profile data was recorded. |

### Notes

- Supply either the 'account' slug (up to 64 lowercase alphanumeric characters and hyphens) or a full careers 'url' in the request.
- The returned department IDs, location values, workplaces, and worktypes correspond to valid filter arguments for [workable/employer-jobs](/apis/workable/employer-jobs).
- Timestamps in 'observed_at_ms' are expressed in epoch milliseconds.
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer.json`](../../../catalog/models/workable/employer.json) · Store page: https://www.sandbase.ai/model/workable/employer
