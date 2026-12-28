# Greenhouse Job API: pricing, parameters and code examples

`greenhouse/job` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/greenhouse.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=greenhouse%2Fjob#inspect)

**Price:** about $0.01 per call · **Modes:** sync

When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or application questions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Fjob#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=greenhouse%2Fjob#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/job", "board_token": "discord", "job_id": "8945798002"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/job', {'board_token': 'discord', 'job_id': '8945798002'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("greenhouse/job", {
  "board_token": "discord",
  "job_id": "8945798002"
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
	result, err := c.Run(ctx, "greenhouse/job", sandbase.Params{
		"board_token": "discord",
		"job_id": "8945798002",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/greenhouse/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted job page URL https://job-boards.greenhouse.io/<token>/jobs/<id> (or boards.greenhouse.io, the embed job_app URL with for= and token=, or the .eu.greenhouse.io variants for EU-hosted boards such as…  |
| `job_id` | string |  | Job post id from jobs/search items[].id or the /jobs/<id> path. Pattern: ^[0-9]{1,20}$.  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

This API retrieves full details for a single Greenhouse job posting, including the job description in both HTML and plain text, department and office assignments, pay transparency ranges, and application form questions. It requires either a job page URL or a combination of the employer's board token and the specific job ID.

### Use cases

- Display the complete formatted job description and location details on an internal career portal.
- Extract compensation bands and currency details to analyze industry salary benchmarks.
- Inspect application form questions and required candidate input fields before redirecting applicants.
- Sync departmental hierarchies and internal requisition IDs into an applicant tracking system.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord", "job_id": "8945798002"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `job_id` | string | No | Job post id from jobs/search items[].id or the /jobs/<id> path. Pattern: ^[0-9]{1,20}$. |
| `url` | string | No | A pasted job page URL https://job-boards.greenhouse.io/<token>/jobs/<id> (or boards.greenhouse.io, the embed job_app URL with for= and token=, or the .eu.greenhouse.io variants for EU-hosted boards such as https://job-boards.eu.greenhouse.io/<token>/jobs/<id>). Exactly one of url or board_token+job_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "absolute_url": "https://job-boards.greenhouse.io/discord/jobs/8945798002",
  "application_deadline": null,
  "apply_url": "https://job-boards.greenhouse.io/discord/jobs/8945798002",
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "company_name": "Discord",
  "content_html": "<div class=\"content-intro\"><p>Discord has a highly engaged community of millions of daily active users who use the platform for many different reasons, but t...",
  "content_text": "Discord has a highly engaged community of millions of daily active users who use the platform for many different reasons, but there’s one thing that nearly e...",
  "departments": [
    {
      "child_ids": [],
      "id": 4099568002,
      "name": "Advertising Solutions",
      "parent_id": 4109059002
    }
  ],
  "first_published": "2026-11-19T21:12:00-05:00",
  "id": 8945798002,
  "internal_job_id": 6585097002,
  "language": "en",
  "location": "Los Angeles Metropolitan Area or New York City Metropolitan Area",
  "metadata": [
    {
      "id": 4105571002,
      "name": "Featured on Website",
      "value": "",
      "value_type": "multi_select"
    }
  ],
  "observed_at_ms": 1797265720388,
  "offices": [
    {
      "child_ids": [],
      "id": 4105189002,
      "location": "Los Angeles, California, United States",
      "name": "Los Angeles, CA",
      "parent_id": 4145855002
    }
  ],
  "pay_ranges": [
    {
      "blurb": "<p><em>This position is commission-based and is eligible for variable incentive. The On Target Earnings (OTE) range for this full-time position is listed bel...",
      "currency": "USD",
      "max_cents": 30600000,
      "min_cents": 27200000,
      "title": "On Target Earnings"
    }
  ],
  "questions": [
    {
      "description": null,
      "fields": [
        {
          "name": "first_name",
          "type": "input_text",
          "values": []
        }
      ],
      "label": "First Name",
      "required": true
    }
  ],
  "requisition_id": "R-107498",
  "source": "greenhouse.io",
  "title": "Account Executive, Media & Entertainment",
  "updated_at": "2026-12-08T14:53:31-05:00"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numerical identifier for the public job post. |
| `title` | The public title of the job opening. |
| `content_html` | The complete job posting description formatted as HTML. |
| `content_text` | The unformatted, plain text version of the job posting description. |
| `departments[].name` | The name of the department or team associated with the job listing. |
| `offices[].location` | The physical location string assigned to the associated office, including city, state, and country. |
| `pay_ranges[].min_cents` | The minimum advertised salary or target earnings expressed in cents of the specified currency. |
| `pay_ranges[].max_cents` | The maximum advertised salary or target earnings expressed in cents of the specified currency. |
| `questions[].label` | The display label for an application form prompt or field. |
| `updated_at` | The ISO 8601 timestamp with timezone offset indicating when the posting was last modified. |

### Notes

- Requests require either a direct job posting `url` or both `board_token` and `job_id`; providing both sets of parameters is not necessary.
- Salary limits in `pay_ranges` are represented as integer cents rather than base currency units (for example, 27200000 equals 272,000 USD).
- To find valid job IDs across an entire company board, use [greenhouse/jobs](/apis/greenhouse/jobs) or [greenhouse/search](/apis/greenhouse/search).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/job.json`](../../../catalog/models/greenhouse/job.json) · Store page: https://www.sandbase.ai/model/greenhouse/job
