# Ashby Jobs API: pricing, parameters and code examples

`ashby/jobs` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ashby.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ashby%2Fjobs#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Start here with a board slug to enumerate openings.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ashby%2Fjobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ashby%2Fjobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/jobs", "board": "ashby"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/jobs', {'board': 'ashby'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ashby/jobs", {
  "board": "ashby"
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
	result, err := c.Run(ctx, "ashby/jobs", sandbase.Params{
		"board": "ashby",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ashby/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings such as includeCompensation=true are ignored). Exactly one of board or…  |
| `page` | number |  | 1-based page over the (filtered) list; pass next_page back here.  |
| `team` | string |  | Exact team name, case-insensitive (e.g. EMEA Engineering); team names come from board.  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: `^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]\|%(?:2[067BbCcDdEe]\|3[0-9]\|4[1-9A-Fa-f]\|5[0-9AaFf]\|6[1-9A-Fa-f]\|7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]\|%(?:2[67BbCcDdEe]\|3[0-9]\|4[1-9A-Fa-f]\|5[0-9AaFf]\|6[1-9A-Fa-f]\|7[0-9Aa])))?$`.  |
| `remote` | boolean |  | Keep only postings flagged remote (true) or not remote (false).  |
| `keyword` | string |  | Case-insensitive substring matched against the title by this program (the API has no filter). Whitespace-only is rejected.  |
| `location` | string |  | Case-insensitive substring matched against the primary location, every secondary location and their postal-address fragments (e.g. Canada, Remote - US).  |
| `per_page` | number |  | Items per page; up to 1000, so one call can return a whole board.  |
| `department` | string |  | Exact department name, case-insensitive (e.g. Engineering).  |
| `workplace_type` | string |  | Ashby workplace type, case-insensitive: Remote, Hybrid or OnSite.  |
| `employment_type` | string |  | Ashby employment type, case-insensitive: FullTime, PartTime, Intern, Contract or Temporary.  |

## Details

Returns all active job postings from an employer's Ashby job board, including locations, employment types, application links, and structured compensation tiers. It requires either the employer's board slug or full board URL, with optional client-side filters for keywords, department, team, location, and workplace type. Job descriptions are omitted and must be retrieved separately.

### Use cases

- List all open positions for a target employer to monitor active hiring trends.
- Filter job openings across departments or teams to find specific roles such as engineering or sales.
- Extract published salary bands, equity offerings, and bonuses across geographic compensation tiers.
- Identify fully remote job opportunities and their supported regional and secondary locations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "ashby"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: `^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]\|%(?:2[067BbCcDdEe]\|3[0-9]\|4[1-9A-Fa-f]\|5[0-9AaFf]\|6[1-9A-Fa-f]\|7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]\|%(?:2[67BbCcDdEe]\|3[0-9]\|4[1-9A-Fa-f]\|5[0-9AaFf]\|6[1-9A-Fa-f]\|7[0-9Aa])))?$`. |
| `department` | string | No | Exact department name, case-insensitive (e.g. Engineering). |
| `employment_type` | string | No | Ashby employment type, case-insensitive: FullTime, PartTime, Intern, Contract or Temporary. |
| `keyword` | string | No | Case-insensitive substring matched against the title by this program (the API has no filter). Whitespace-only is rejected. |
| `location` | string | No | Case-insensitive substring matched against the primary location, every secondary location and their postal-address fragments (e.g. Canada, Remote - US). |
| `page` | number | No | 1-based page over the (filtered) list; pass next_page back here. |
| `per_page` | number | No | Items per page; up to 1000, so one call can return a whole board. |
| `remote` | boolean | No | Keep only postings flagged remote (true) or not remote (false). |
| `team` | string | No | Exact team name, case-insensitive (e.g. EMEA Engineering); team names come from board. |
| `url` | string | No | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings such as includeCompensation=true are ignored). Exactly one of board or url. Pattern: ^https?://. |
| `workplace_type` | string | No | Ashby workplace type, case-insensitive: Remote, Hybrid or OnSite. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_version": "1",
  "board": "ashby",
  "board_url": "https://jobs.ashbyhq.com/ashby",
  "count": 25,
  "filters": {
    "department": null,
    "employment_type": null,
    "keyword": null,
    "location": null,
    "remote": null,
    "team": null,
    "workplace_type": null
  },
  "items": [
    {
      "address": {
        "country": "European Union",
        "locality": null,
        "postal_code": null,
        "region": null
      },
      "apply_url": "https://jobs.ashbyhq.com/Ashby/7458d4e9-da2e-47bd-98cb-adfda43d42b2/application",
      "compensation": {
        "salary_summary": "€150K - €250K",
        "summary_components": [
          {
            "currency": "EUR",
            "id": null,
            "interval": "1 YEAR",
            "max_value": null,
            "min_value": null,
            "summary": null,
            "type": "Bonus"
          }
        ],
        "tier_summary": "€150K – €250K • Offers Equity • Offers Bonus",
        "tiers": [
          {
            "additional_information": null,
            "components": [
              {
                "currency": "EUR",
                "id": "04679796-e0e4-4d9b-a5c0-0cad3ff8ae95",
                "interval": "1 YEAR",
                "max_value": null,
                "min_value": null,
                "summary": "Offers Bonus",
                "type": "Bonus"
              }
            ],
            "id": "f1284fac-20e9-4ed0-9a10-776d526a636c",
            "tier_summary": "€150K – €250K • Offers Equity • Offers Bonus",
            "title": "EU"
          }
        ]
      },
      "department": "Engineering",
      "employment_type": "FullTime",
      "id": "7458d4e9-da2e-47bd-98cb-adfda43d42b2",
      "is_listed": true,
      "is_remote": true,
      "job_url": "https://jobs.ashbyhq.com/Ashby/7458d4e9-da2e-47bd-98cb-adfda43d42b2",
      "location": "Remote - European Union",
      "published_at": "2024-03-04T14:29:08.532+00:00",
      "secondary_locations": [
        {
          "address": {
            "country": "Spain",
            "locality": "Spain",
            "postal_code": null,
            "region": "Spain"
          },
          "location": "Spain"
        }
      ],
      "show_compensation": true,
      "team": "EMEA Engineering",
      "title": "Engineering Manager - EU",
      "workplace_type": "Remote"
    }
  ],
  "matched": 65,
  "next_page": 2,
  "observed_at_ms": 1797262249796,
  "page": 1,
  "per_page": 25,
  "source": "ashbyhq.com",
  "source_url": "https://api.ashbyhq.com/posting-api/job-board/ashby?includeCompensation=true",
  "total": 65,
  "total_pages": 3
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].id` | The unique UUID identifier for the job posting. |
| `items[].title` | The job title of the posting. |
| `items[].department` | The department name the role belongs to, such as Engineering or Sales. |
| `items[].employment_type` | The type of employment contract, such as FullTime or PartTime. |
| `items[].is_remote` | A boolean indicating whether the job allows remote work. |
| `items[].location` | The primary display location name for the role. |
| `items[].secondary_locations[].location` | Additional location names where candidates may be based. |
| `items[].published_at` | The ISO 8601 UTC timestamp when the job posting was published. |
| `items[].compensation.salary_summary` | A formatted string summarizing the overall salary range and currency. |
| `items[].compensation.tiers[].components[].type` | The compensation component category, such as Salary, Bonus, Commission, or EquityPercentage. |

### Notes

- Supply exactly one of `board` (the board slug) or `url` (the full Ashby board URL).
- Results are paginated using `page` and `per_page` (supporting up to 1000 items per page), with subsequent requests using the returned `next_page` index.
- Valid values for `employment_type` include FullTime, PartTime, Intern, Contract, and Temporary, while `workplace_type` accepts Remote, Hybrid, or OnSite.
- This endpoint omits full role descriptions and candidate deadlines; query [ashby/job](job.md) with a posting ID to fetch detailed job profiles.
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/jobs.json`](../../../catalog/models/ashby/jobs.json) · Store page: https://www.sandbase.ai/model/ashby/jobs
