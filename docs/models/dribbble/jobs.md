# Dribbble Open Design Jobs API: pricing, parameters and code examples

`dribbble/jobs` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fjobs#inspect)

**Price:** from $0.088355 per run, depending on parameters · **Modes:** sync

List currently open design jobs on Dribbble with optional filtering by title, company, or location.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.088355 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.088355)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("dribbble/jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "dribbble/jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/dribbble/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Keeps jobs whose title, company or location contains this word, such as Remote or Senior. Left out, all open jobs.  |

## Details

This endpoint returns active design job postings on Dribbble, including role titles, company names, locations, and posting timestamps. You can filter the listings by providing a keyword matching role or location details, or set a limit to control the number of returned entries.

### Use cases

- Track newly listed remote design positions for internal job boards.
- Monitor hiring activity across specific design studios and agencies.
- Filter design listings by specific role titles such as Motion Designer or UI/UX Designer.
- Collect direct application URLs for active creative job vacancies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Keeps jobs whose title, company or location contains this word, such as Remote or Senior. Left out, all open jobs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "jobs",
  "count": 37,
  "platform": "dribbble",
  "results": [
    {
      "company_logo_url": "https://cdn.dribbble.com/userupload/48846896/file/b77970cea67bb21a2a54bc243d85ca36.png?resize=24x24",
      "company_name": "EFK",
      "id": "309746",
      "is_remote": true,
      "location": "Remote",
      "platform": "dribbble",
      "posted_at": "2026-08-27T16:30:08+00:00",
      "posted_text": "Posted 1 day ago",
      "title": "Motion Designer / Video Editor",
      "url": "https://dribbble.com/jobs/309746-Motion-Designer-Video-Editor"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of job listings returned in the response. |
| `results[].id` | Unique identifier for the job posting on Dribbble. |
| `results[].title` | Title of the open position. |
| `results[].company_name` | Name of the hiring company. |
| `results[].company_logo_url` | URL to the image file of the company logo. |
| `results[].location` | Stated geographic location or remote status for the role. |
| `results[].is_remote` | Boolean indicating whether the position permits remote work. |
| `results[].posted_at` | ISO 8601 timestamp representing when the job was originally posted. |
| `results[].posted_text` | Relative time display text visible on the Dribbble job listing page. |
| `results[].url` | Direct URL to view the job posting on Dribbble. |

### Notes

- A single call returns approximately 35 open listings when keyword is omitted.
- The keyword parameter matches text found within the title, company name, or location fields.
- Setting limit trims the maximum number of items in results to that integer without retrieving additional pages.

### Pricing

$0.088355 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/jobs.json`](../../../catalog/models/dribbble/jobs.json) · Store page: https://www.sandbase.ai/model/dribbble/jobs
