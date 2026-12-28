# WeChat MP Account Owner Details API: pricing, parameters and code examples

`wechat-mp/account-principal` · data API · WeChat MP · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wechat-mp.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wechat-mp%2Faccount-principal#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Look up official owner and verification details for a WeChat Official Account using its identifier or name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Faccount-principal#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Faccount-principal#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wechat-mp/account-principal", "account": "36氪"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wechat-mp/account-principal', {'account': '36氪'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wechat-mp/account-principal", {
  "account": "36氪"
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
	result, err := c.Run(ctx, "wechat-mp/account-principal", sandbase.Params{
		"account": "36氪",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wechat-mp/account-principal` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `account` | string | yes | Identifies the target WeChat Official Account using its WeChat ID, raw ID (starting with gh_), or a resolvable account/article URL. It does not accept personal WeChat IDs. Used by account_principal (for publisher…  |

## Details

This endpoint returns ownership metadata, verification status, and raw identifiers for a target WeChat Official Account. It accepts an account identifier such as a WeChat ID, raw gh_ ID, or resolvable URL.

### Use cases

- Verify the registered legal entity behind a brand's WeChat Official Account.
- Retrieve the unique gh_ raw identifier needed for downstream account queries.
- Confirm official account verification status during partner due diligence.
- Audit brand authenticity across public WeChat media channels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wechat-mp/account-principal" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"account": "36氪"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | Yes | Identifies the target WeChat Official Account using its WeChat ID, raw ID (starting with gh_), or a resolvable account/article URL. It does not accept personal WeChat IDs. Used by account_principal (for publisher profile metadata), account_articles (for historical post lists), and account_today_articles (for posts published today). account_articles and account_today_articles also accept the full account name and match it exactly: the name is used only when exactly one account has that name. If no account or more than one account has that name, the request returns 422. In that case, call account_search to get the account's ghid (the raw ID starting with gh_), then pass it as account. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "account_principal",
  "platform": "wechat_oa",
  "results": {
    "company_name": "北京多氪信息科技有限公司",
    "ghid": "gh_240fbf8b33e4",
    "name": "36氪",
    "platform": "wechat_oa",
    "verify_status": true
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the action executed by the API. |
| `platform` | The target platform code for the query. |
| `results.company_name` | The legal name of the organization or company that owns the official account. |
| `results.ghid` | The raw system identifier of the official account, starting with gh_. |
| `results.name` | The public display name of the WeChat Official Account. |
| `results.platform` | The platform identifier associated with the result object. |
| `results.verify_status` | A boolean flag indicating whether the account has completed official platform verification. |

### Notes

- Accepts a WeChat ID, raw gh_ ID, or resolvable account/article URL.
- Personal WeChat IDs are not supported.
- Account names that do not match exactly one account return an HTTP 422 error.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wechat-mp/account-principal.json`](../../../catalog/models/wechat-mp/account-principal.json) · Store page: https://www.sandbase.ai/model/wechat-mp/account-principal
