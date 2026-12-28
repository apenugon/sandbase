# Instagram User About Account Info API: pricing, parameters and code examples

`instagram/v2/user-about-info` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv2%2Fuser-about-info#inspect)

**Price:** $0.002 per call · **Modes:** sync

Retrieve metadata from an Instagram profile's About this account panel, including registration date, country of location, and verification details. Accepts either a username, full profile URL, or user ID.

## Pricing

- **$0.002 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fuser-about-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fuser-about-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v2/user-about-info", "username": "instagram"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v2/user-about-info', {'username': 'instagram'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v2/user-about-info", {
  "username": "instagram"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "instagram/v2/user-about-info", sandbase.Params{
		"username": "instagram",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v2/user-about-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string |  | User ID  |
| `username` | string |  | Username  |

## Details

This endpoint returns the public background details displayed in an Instagram profile's About this account section. It supplies account registration dates, verification dates, country location, and verification status. Requests require either a valid Instagram username, full profile URL, or numeric user ID.

### Use cases

- Verify the geographic origin and registration age of influencer accounts.
- Inspect verification timestamps during account security audits.
- Identify newly registered profiles suspected of brand impersonation.
- Assess account authenticity by reviewing registration dates and location history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v2/user-about-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "instagram"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | No | Username |
| `user_id` | string | No | User ID |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "accounts_with_shared_followers": null,
    "country": "United States",
    "date_joined": "February 2012",
    "date_joined_as_timestamp": 1328054400,
    "date_verified": "November 2026",
    "date_verified_as_timestamp": 1793491200,
    "former_usernames": 0,
    "id": 25025320,
    "is_verified": true,
    "username": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.country` | The primary country or region associated with the account. |
| `data.date_joined` | Human-readable month and year when the account joined Instagram. |
| `data.date_joined_as_timestamp` | Unix timestamp representing the date the account joined. |
| `data.date_verified` | Human-readable month and year when the account received verification. |
| `data.date_verified_as_timestamp` | Unix timestamp representing the verification date. |
| `data.id` | Unique numeric identifier for the Instagram user. |
| `data.is_verified` | Boolean flag indicating whether the account holds a verified badge. |
| `data.former_usernames` | Total count of previous usernames associated with the account. |

### Notes

- Provide either username or user_id; passing a full profile URL in the username field is also supported.
- The data.username and data.accounts_with_shared_followers fields return as null in responses.
- The former_usernames field returns 0 if previous username history is unavailable.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/v2/user-about-info.json`](../../../../catalog/models/instagram/v2/user-about-info.json) · Store page: https://www.sandbase.ai/model/instagram/v2/user-about-info
