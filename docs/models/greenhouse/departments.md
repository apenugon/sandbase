# Greenhouse Departments API: pricing, parameters and code examples

`greenhouse/departments` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/greenhouse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=greenhouse%2Fdepartments#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To discover department ids for search or to see how openings spread across departments.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Fdepartments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Fdepartments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/departments", "board_token": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/departments', {'board_token': 'discord'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("greenhouse/departments", {
  "board_token": "discord"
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
	result, err := c.Run(ctx, "greenhouse/departments", sandbase.Params{
		"board_token": "discord",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/greenhouse/departments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |
| `include_jobs` | boolean |  | Include each department's open posts (id, title, location, url). Default false keeps the result small.  |

## Details

Returns the department structure and job counts for an employer's public Greenhouse job board. It requires either a Greenhouse board token or a direct board URL. When requested, it can also return the list of open job posts associated with each department.

### Use cases

- Discover valid department IDs to filter job listings in search endpoints.
- Map the organizational hierarchy of an employer by inspecting parent and child department IDs.
- Track which business units currently have active hiring demand based on open job counts.
- Retrieve all active job postings grouped directly by department when the include_jobs flag is enabled.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/departments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `include_jobs` | boolean | No | Include each department's open posts (id, title, location, url). Default false keeps the result small. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 58,
  "departments": [
    {
      "child_ids": [],
      "id": 4074069002,
      "job_count": 1,
      "name": "Accounting",
      "parent_id": 4094262002
    }
  ],
  "observed_at_ms": 1797262236007,
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord/departments"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `board_token` | The unique slug identifier representing the employer on Greenhouse. |
| `board_url` | The direct web address of the employer's hosted Greenhouse job board. |
| `count` | Total number of department objects returned in the departments list. |
| `departments[].id` | Greenhouse's internal unique integer identifier for the department. |
| `departments[].name` | The human-readable name of the department. |
| `departments[].parent_id` | The integer ID of the parent department, or null if the department is at the root level. |
| `departments[].child_ids` | An array of integer department IDs that sit directly beneath this department in the hierarchy. |
| `departments[].job_count` | The number of active job postings assigned to this specific department. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when this data was fetched from the source. |
| `source_url` | The upstream Greenhouse API endpoint URL used to retrieve the department data. |

### Notes

- Requests must supply exactly one identifier: either `board_token` or a supported Greenhouse `url` (including standard and `.eu.greenhouse.io` domains).
- Set `include_jobs` to true to expand each department entry with its associated job records, or leave it false to keep response payloads small.
- To retrieve full job listings across the entire board without department grouping, use [greenhouse/jobs](/apis/greenhouse/jobs), or fetch company office locations with [greenhouse/offices](/apis/greenhouse/offices).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/departments.json`](../../../catalog/models/greenhouse/departments.json) · Store page: https://www.sandbase.ai/model/greenhouse/departments
