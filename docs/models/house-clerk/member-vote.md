# House Clerk Member Vote API: pricing, parameters and code examples

`house-clerk/member-vote` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/u-s-house-clerk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=house-clerk%2Fmember-vote#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Answering 'how did member X vote on roll call N of session S of the Cth Congress'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=house-clerk%2Fmember-vote#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=house-clerk%2Fmember-vote#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member-vote", "bioguide_id": "O000172", "congress": 119, "roll": 145, "session_param": 1}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member-vote', {'bioguide_id': 'O000172', 'congress': 119, 'roll': 145, 'session_param': 1})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("house-clerk/member-vote", {
  "bioguide_id": "O000172",
  "congress": 119,
  "roll": 145,
  "session_param": 1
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
	result, err := c.Run(ctx, "house-clerk/member-vote", sandbase.Params{
		"bioguide_id": "O000172",
		"congress": 119,
		"roll": 145,
		"session_param": 1,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/house-clerk/member-vote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `roll` | number | yes | Roll.  |
| `congress` | number | yes | Congress.  |
| `bioguide_id` | string | yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$.  |
| `session_param` | number | yes | Session.  |

## Details

This API retrieves how an individual U.S. House representative voted on a specific roll call vote, along with the overall vote outcome and vote totals. It requires the member's Bioguide ID, the Congress number, session number, and roll call number.

### Use cases

- Checking whether a specific representative voted for or against a key legislative bill.
- Displaying an individual lawmaker's vote on an issue tracker or constituent scorecard.
- Auditing whether a member was present or not voting during a particular roll call.
- Comparing an individual member's recorded vote against the aggregate chamber result.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member-vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172", "congress": 119, "roll": 145, "session_param": 1}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$. |
| `congress` | number | Yes | Congress. |
| `roll` | number | Yes | Roll. |
| `session_param` | number | Yes | Session. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bill_number": "HR1",
  "congress": 119,
  "date": "2025-05-22",
  "description": "One Big Beautiful Act",
  "legis_num": "H R 1",
  "member": {
    "bioguide_id": "O000172",
    "member_url": "https://clerk.house.gov/Members/O000172",
    "name": "Ocasio-Cortez",
    "party": "D",
    "role": "legislator",
    "sort_name": "Ocasio-Cortez",
    "state": "NY",
    "vote": "Nay"
  },
  "observed_at_ms": 1797262503745,
  "page_url": "https://clerk.house.gov/Votes/2025145",
  "question": "On Passage",
  "result": "Passed",
  "roll": 145,
  "session": 1,
  "source_url": "https://clerk.house.gov/evs/2025/roll145.xml",
  "time": "6:54 AM",
  "totals": {
    "nay": 214,
    "not_voting": 2,
    "present": 1,
    "yea": 215
  },
  "vote_id": "2025145",
  "vote_type": "YEA-AND-NAY",
  "year": 2025
}
```

### Response fields

| Field | Meaning |
|---|---|
| `member.vote` | The vote position cast by the specified member, such as 'Yea', 'Nay', or 'Not Voting'. |
| `member.bioguide_id` | The unique Biographical Directory of Congress identifier for the representative. |
| `question` | The formal question or procedural motion acted upon, such as 'On Passage'. |
| `result` | The final outcome of the roll call vote, such as 'Passed'. |
| `bill_number` | The bill identifier associated with the roll call vote, such as 'HR1'. |
| `date` | The calendar date when the vote took place, formatted as YYYY-MM-DD. |
| `totals.yea` | The total number of affirmative votes cast across the full chamber. |
| `totals.nay` | The total number of negative votes cast across the full chamber. |

### Notes

- The bioguide_id parameter is case-insensitive and requires one letter followed by six digits (for example, 'O000172').
- To view the complete voting roster for an entire roll call, call [house-clerk/vote](/apis/house-clerk/vote).
- To view multiple roll call votes cast by the same lawmaker, query [house-clerk/member-votes](/apis/house-clerk/member-votes).
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member-vote.json`](../../../catalog/models/house-clerk/member-vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/member-vote
