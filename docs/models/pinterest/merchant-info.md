# Pinterest Merchant Verification Status API: pricing, parameters and code examples

`pinterest/merchant-info` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fmerchant-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up verified merchant details, compliance records, and profile badges for a Pinterest account using its username.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fmerchant-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fmerchant-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/merchant-info", "username": "sephora"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/merchant-info', {'username': 'sephora'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/merchant-info", {
  "username": "sephora"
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
	result, err := c.Run(ctx, "pinterest/merchant-info", sandbase.Params{
		"username": "sephora",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/merchant-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |

## Details

This endpoint returns merchant review status and program details for a specific Pinterest account. It provides information about verified merchant standing, evaluation criteria, and associated profile badges. Requests require a Pinterest user handle.

### Use cases

- Audit whether an e-commerce brand holds verified merchant status on Pinterest.
- Inspect sustainability, inclusivity, and sourcing badges displayed on seller profiles.
- Monitor when an account last satisfied Pinterest merchant compliance guidelines.
- Verify brand identity and legitimacy before entering affiliate partnerships.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/merchant-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "sephora"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "merchant_info",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:15:41+00:00",
    "is_inspirational": true,
    "is_verified_merchant": true,
    "last_compliant_at": "2026-12-27T10:53:44+00:00",
    "platform": "pinterest",
    "profile_badges": [
      "inclusive"
    ],
    "review_criteria": [
      "EDITORIAL_BLOGS"
    ],
    "status": "ACCEPTED",
    "user_id": "98938660472228604",
    "username": "sephora",
    "verified_at": "2020-01-01T00:00:00+00:00"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.is_verified_merchant` | Indicates whether the account is recognized as an approved verified merchant. |
| `results.status` | Current review status of the merchant account, such as ACCEPTED. |
| `results.profile_badges[]` | Attribute badge assigned to the merchant profile, such as eco-friendly or inclusive. |
| `results.review_criteria[]` | Topic or policy area assessed during the merchant evaluation process. |
| `results.verified_at` | Timestamp indicating when the merchant status was originally approved. |
| `results.last_compliant_at` | Timestamp of the most recent check where the merchant met compliance rules. |
| `results.user_id` | Unique numeric identifier for the Pinterest account. |

### Notes

- Usernames may be supplied with or without a leading '@' symbol.
- Full profile web URLs are not accepted in the username field.
- Timestamps are returned as ISO 8601 strings in UTC.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/merchant-info.json`](../../../catalog/models/pinterest/merchant-info.json) · Store page: https://www.sandbase.ai/model/pinterest/merchant-info
