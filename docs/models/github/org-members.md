# GitHub Public Organization Members API: pricing, parameters and code examples

`github/org-members` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Forg-members#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

List public members of a GitHub organization using an organization name or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Forg-members#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Forg-members#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/org-members", "org": "microsoft"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/org-members', {'org': 'microsoft'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/org-members", {
  "org": "microsoft"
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
	result, err := c.Run(ctx, "github/org-members", sandbase.Params{
		"org": "microsoft",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/org-members` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `org` | string | yes | An organization name such as microsoft, or its GitHub link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns users who have made their membership in a specified GitHub organization public. It requires an organization name or direct GitHub organization link as input. Responses include user handles, profile names, profile links, and avatar image links.

### Use cases

- Identify open-source contributors affiliated with a specific company or team.
- Audit publicly visible team members associated with an organization.
- Extract public employee GitHub handles to map developer ecosystems.
- Track changes in an organization's public roster across multiple calls.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/org-members" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"org": "microsoft"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `org` | string | Yes | An organization name such as microsoft, or its GitHub link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "org_members",
  "count": 30,
  "next_page_token": "pt1.f69AaiktMmColX8D1pKKFpJVInn0tJOv_CtO1vMSJgYjiyOd67xFpm4OfTHBCIM7VSDvutLAJe7ypmEXOvT0NPQKMuxQRBkJtNVXmDSDpgXyv22qin6VYrcQIRgGRTdBJB01T2vGSE1_Y2qBGaHVlqLZt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "github",
  "results": [
    {
      "avatar_url": "https://avatars.githubusercontent.com/u/217092?s=96&v=4",
      "display_name": "Petr Pokorny",
      "org": "microsoft",
      "platform": "github",
      "rank": 1,
      "url": "https://github.com/0101",
      "username": "0101"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of member records returned in the current response. |
| `next_page_token` | Pagination token to pass as page_token in the next request to fetch subsequent members. |
| `pagination.has_more` | Indicates whether additional pages of member records are available. |
| `results[].username` | GitHub handle of the organization member. |
| `results[].display_name` | Public display name of the member. |
| `results[].url` | Web URL to the member's GitHub profile. |
| `results[].avatar_url` | Direct URL to the member's profile picture. |
| `results[].rank` | Numerical order of the member in the returned results. |

### Notes

- Accepts either a short organization handle or a full GitHub organization URL.
- Returns only members who chose public visibility for their organization membership; organizations where no members have done so return an empty list.
- To retrieve subsequent pages, supply next_page_token as page_token while keeping the org parameter unchanged.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/org-members.json`](../../../catalog/models/github/org-members.json) · Store page: https://www.sandbase.ai/model/github/org-members
