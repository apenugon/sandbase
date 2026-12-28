# Greenhouse Offices API: pricing, parameters and code examples

`greenhouse/offices` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/greenhouse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=greenhouse%2Foffices#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To discover office ids for search or to see where an employer is hiring.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Foffices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Foffices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/offices", "board_token": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/offices', {'board_token': 'discord'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("greenhouse/offices", {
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
	result, err := c.Run(ctx, "greenhouse/offices", sandbase.Params{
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

Same call via the path form: `POST /v1/api/greenhouse/offices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

The Greenhouse Offices API returns an employer's office directory, including location details, parent-child office hierarchies, and open job counts per office and department. Requests require exactly one identifier: either the company's Greenhouse board token or a valid job board URL.

### Use cases

- Discover office IDs needed to filter vacancy searches by physical location.
- Map the geographic hierarchy and branch structure of an employer's organization.
- Identify which office locations actively have open roles and quantify regional hiring distribution.
- Evaluate department-level hiring counts within specific regional offices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/offices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 18,
  "observed_at_ms": 1797262241630,
  "offices": [
    {
      "child_ids": [],
      "departments": [],
      "id": 4120567002,
      "job_count": 0,
      "location": "Amsterdam, North Holland, Netherlands",
      "name": "Amsterdam, Netherlands",
      "parent_id": 4145856002
    }
  ],
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord/offices"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of office records returned for the job board. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the office data was observed. |
| `offices[].id` | Unique numerical identifier for the office. |
| `offices[].name` | Display name of the office. |
| `offices[].location` | Geographic location string (e.g., city, state, country), or null if not set. |
| `offices[].parent_id` | Numerical identifier of the parent office in the hierarchy, or null for root offices. |
| `offices[].job_count` | Total number of active job listings associated with this office. |
| `offices[].departments[].name` | Name of an active hiring department situated at this office. |
| `offices[].departments[].job_count` | Number of open jobs listed under this specific department at this office. |

### Notes

- You must provide exactly one of `board_token` or `url`, supporting both standard and EU-hosted (`.eu.greenhouse.io`) Greenhouse URLs.
- Office relationships form a nested tree represented by `parent_id` and `child_ids` arrays.
- To view organizational divisions rather than physical locations, query [greenhouse/departments](/apis/greenhouse/departments), or fetch individual listings using [greenhouse/jobs](/apis/greenhouse/jobs).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/offices.json`](../../../catalog/models/greenhouse/offices.json) · Store page: https://www.sandbase.ai/model/greenhouse/offices
