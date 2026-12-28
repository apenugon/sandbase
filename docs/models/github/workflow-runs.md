# GitHub Actions Workflow Runs API: pricing, parameters and code examples

`github/workflow-runs` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fworkflow-runs#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List GitHub Actions workflow runs for a repository, ordered with newest runs first. Requires a public repository URL or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fworkflow-runs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fworkflow-runs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/workflow-runs", "url": "https://github.com/fastapi/fastapi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/workflow-runs', {'url': 'https://github.com/fastapi/fastapi'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/workflow-runs", {
  "url": "https://github.com/fastapi/fastapi"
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
	result, err := c.Run(ctx, "github/workflow-runs", sandbase.Params{
		"url": "https://github.com/fastapi/fastapi",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/workflow-runs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The repository's GitHub link, such as https://github.com/fastapi/fastapi, or owner/repo.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns GitHub Actions workflow execution history for a repository, including run statuses, durations, and branches. It requires a repository URL or an owner/repo string. Consecutive pages are accessed using the cursor token provided in each response.

### Use cases

- Track build failure rates and durations across recent repository workflows.
- Audit CI/CD pipeline outcomes for specific branches.
- Aggregate historical workflow execution metrics for developer dashboards.
- Monitor automated test results across open-source dependencies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/workflow-runs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/fastapi/fastapi"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The repository's GitHub link, such as https://github.com/fastapi/fastapi, or owner/repo. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "workflow_runs",
  "count": 25,
  "next_page_token": "pt1.MmzUHqJTwaNotTXI671ahXa9XVJpDaKw1lVP7jcvE4Tyj5hwBHr3CDDuSt-lJg79ttIHMLr5jdQyQQS4dXdhXqa7TgZ64E1m0v2JjCgRXtuSralHqTDX4J2fJlTyYvdS-SHWnSH9NmTbD2R8oYkAKbk4r...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "github",
  "results": [
    {
      "branch": "master",
      "conclusion": "success",
      "created_at": "2026-12-27T14:31:31+00:00",
      "duration_text": "21s",
      "id": "52123224088",
      "platform": "github",
      "rank": 1,
      "repository": "fastapi/fastapi",
      "run_number": 395,
      "status": "completed",
      "title": "Guard Dependencies",
      "url": "https://github.com/fastapi/fastapi/actions/runs/52123224088",
      "workflow_name": "Guard Dependencies",
      "workflow_path": ".github/workflows/guard-dependencies.yml"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of workflow run records returned in the current page. |
| `next_page_token` | Token string used to fetch the subsequent page of results. |
| `results[].id` | Unique numerical identifier for the workflow run. |
| `results[].workflow_name` | Display name of the executed GitHub Actions workflow. |
| `results[].branch` | Git branch associated with the workflow trigger. |
| `results[].status` | Current processing state of the workflow run, such as completed. |
| `results[].conclusion` | Final outcome of the run, such as success or failure. |
| `results[].duration_text` | Total elapsed time taken for the workflow to finish. |
| `results[].run_number` | Incremental run counter for the specific workflow. |

### Notes

- Accepts a full GitHub repository URL or an owner/repo formatted string.
- Returns 25 workflow runs per page, ordered from newest to oldest.
- Pass next_page_token as page_token on following calls until no token is returned.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/workflow-runs.json`](../../../catalog/models/github/workflow-runs.json) · Store page: https://www.sandbase.ai/model/github/workflow-runs
