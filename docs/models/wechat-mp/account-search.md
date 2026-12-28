# WeChat MP Account Search API: pricing, parameters and code examples

`wechat-mp/account-search` · data API · WeChat MP · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wechat-mp.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wechat-mp%2Faccount-search#inspect)

**Price:** $0.024–$0.48 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for WeChat Official Accounts and Mini Programs by keyword. Returns matching entity details including names, aliases, IDs, and profile descriptions.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.024 |
| limit=20 | 0.024 |
| limit=400 | 0.48 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024 * Math.ceil(Math.min(400.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Faccount-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Faccount-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wechat-mp/account-search", "keyword": "科技"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wechat-mp/account-search', {'keyword': '科技'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wechat-mp/account-search", {
  "keyword": "科技"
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
	result, err := c.Run(ctx, "wechat-mp/account-search", sandbase.Params{
		"keyword": "科技",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wechat-mp/account-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 400 (default 20). Billed per block of 20 rows. default `20`; range 1–400 |
| `keyword` | string | yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions…  |
| `account_type` | string |  | Which kind of account to return: official_account or mini_program. Leave it out to get both. The filter runs after the search, so a page can hold fewer rows than usual, or none.  |

## Details

This endpoint retrieves WeChat Official Accounts and Mini Programs matching a given text query. Users supply a keyword and can optionally restrict the search to a specific account type. Each result includes identifiers such as the unique biz ID, ghid, and account verification status.

### Use cases

- Find brand-owned WeChat Official Accounts using brand names or industry terms.
- Discover Mini Programs associated with specific service categories or keywords.
- Extract WeChat account identifiers such as biz IDs and ghids for profile tracking.
- Verify whether an organization operates an official or verified WeChat presence.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wechat-mp/account-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "科技"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions (search_suggestions), and trend indices (wechat_index). It does not search personal WeChat chats. |
| `account_type` | string | No | Which kind of account to return: official_account or mini_program. Leave it out to get both. The filter runs after the search, so a page can hold fewer rows than usual, or none. |
| `limit` | integer | No | Rows to return, 1 to 400 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "account_search",
  "count": 13,
  "platform": "wechat_oa",
  "results": [
    {
      "account_type": "official_account",
      "alias": "KeJiShouX",
      "avatar_url": "http://wx.qlogo.cn/mmhead/Q3auHgzwzM4zmiaiajYIkQaxWsx02nvIeiajxPQH9J4yShHn47BMea2NQ/0",
      "biz": "3534664749",
      "description": "探索科技，发现乐趣",
      "ghid": "gh_021a2971bb29",
      "name": "科技兽",
      "platform": "wechat_oa",
      "verify_flag": 776
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed operation. |
| `count` | The total number of results returned in the response. |
| `results[].account_type` | The entity classification, such as official_account or mini_program. |
| `results[].alias` | The unique public WeChat handle or alias of the account. |
| `results[].avatar_url` | The direct URL to the account profile image. |
| `results[].biz` | The unique base64 or numeric business identifier for the account. |
| `results[].description` | The summary biography or bio text of the account profile. |
| `results[].ghid` | The internal WeChat public account identification string. |
| `results[].name` | The display name of the Official Account or Mini Program. |
| `results[].verify_flag` | The numeric indicator representing the account verification status. |

### Notes

- The account_type parameter filters items after the search step, which can cause a page to return fewer items than the requested limit or none at all.
- The limit parameter accepts values from 1 to 400, with a default value of 20.
- Certain fields such as account_id, ghid, biz, description, and verify_flag can be absent depending on the account configuration.

### Pricing

$0.024 per block of 20 rows: the default 20 rows cost $0.024, up to 400 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wechat-mp/account-search.json`](../../../catalog/models/wechat-mp/account-search.json) · Store page: https://www.sandbase.ai/model/wechat-mp/account-search
