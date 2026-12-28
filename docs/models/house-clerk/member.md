# House Clerk Member API: pricing, parameters and code examples

`house-clerk/member` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/u-s-house-clerk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=house-clerk%2Fmember#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=house-clerk%2Fmember#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=house-clerk%2Fmember#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member", "bioguide_id": "O000172"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member', {'bioguide_id': 'O000172'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("house-clerk/member", {
  "bioguide_id": "O000172"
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
	result, err := c.Run(ctx, "house-clerk/member", sandbase.Params{
		"bioguide_id": "O000172",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/house-clerk/member` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bioguide_id` | string | yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL.  |

## Details

This API retrieves profile details for an active member of the U.S. House of Representatives using their Bioguide ID. It returns contact details, office locations, state and district identifiers, party affiliations, and assigned committees or subcommittees. The endpoint requires a single Bioguide ID or Clerk member URL.

### Use cases

- Look up a representative's Washington, D.C. office address and phone number.
- Retrieve committee and subcommittee assignments along with a member's rank.
- Enrich vote records retrieved from vote endpoints with full biographical details.
- Verify district identifiers and swearing-in dates for current House members.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "congress": 119,
  "member": {
    "bioguide_id": "O000172",
    "caucus": "D",
    "committees": [
      {
        "code": "IF00",
        "kind": "committee",
        "leadership": null,
        "name": "Committee on Energy and Commerce",
        "rank": 18
      }
    ],
    "district": "14th",
    "district_number": 14,
    "elected_date": "2024-11-05",
    "first_name": "Alexandria",
    "formal_name": "Ms. Ocasio-Cortez",
    "hometown": "East Elmhurst",
    "last_name": "Ocasio-Cortez",
    "member_url": "https://clerk.house.gov/Members/O000172",
    "middle_name": null,
    "name": "Alexandria Ocasio-Cortez",
    "office": "250 CHOB",
    "party": "D",
    "phone": "(202) 225-3965",
    "prior_congress": 118,
    "sort_name": "OCASIOCORTEZ,ALEXANDRIA",
    "state": "NY",
    "state_district": "NY14",
    "state_name": "New York",
    "suffix": null,
    "sworn_date": "2025-01-03"
  },
  "observed_at_ms": 1797167765513,
  "publish_date": "December 3, 2026",
  "session": 2,
  "source_url": "https://clerk.house.gov/xml/lists/MemberData.xml"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `congress` | The number of the current Congress as an integer, such as 119. |
| `member.bioguide_id` | The unique alphanumeric identifier assigned to the member by the Biographical Directory of the United States Congress. |
| `member.office` | The member's Capitol Hill office building and room number, such as '250 CHOB'. |
| `member.phone` | The member's official Capitol telephone number formatted with an area code. |
| `member.state_district` | The concatenated two-letter postal state code and district number, such as 'NY14'. |
| `member.sworn_date` | The date the member was sworn into office formatted as YYYY-MM-DD. |
| `member.committees[].code` | The alphanumeric identifier for the committee or subcommittee. |
| `member.committees[].kind` | The classification of the assignment, indicating either 'committee' or 'subcommittee'. |
| `member.committees[].rank` | The member's seniority rank on the specified committee or subcommittee as an integer. |
| `publish_date` | The date the House Clerk roster file was published, formatted as Month Day, Year. |

### Notes

- The 'bioguide_id' parameter accepts either an alphanumeric Bioguide ID (such as 'O000172') or a full Clerk profile URL.
- This endpoint only returns records for current House members; former members are not available.
- Use [house-clerk/members](/apis/house-clerk/members) to retrieve the complete roster or to look up unknown Bioguide IDs.
- To review how this member voted on specific roll calls, query [house-clerk/member-votes](/apis/house-clerk/member-votes).
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member.json`](../../../catalog/models/house-clerk/member.json) · Store page: https://www.sandbase.ai/model/house-clerk/member
