# Douyin Xingtu Creator Business Card API: pricing, parameters and code examples

`douyin/xingtu-v3/gauthor-author-business-card-info` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fxingtu-v3%2Fgauthor-author-business-card-info#inspect)

**Price:** $0.021429 per call · **Modes:** sync

Get the Douyin Creator Marketplace (Xingtu) business-card profile for a specified creator. Use it to review creator identity and business context before campaign outreach.

## Pricing

- **$0.021429 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu-v3%2Fgauthor-author-business-card-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu-v3%2Fgauthor-author-business-card-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/xingtu-v3/gauthor-author-business-card-info", "oAuthorId": "6870161898013196295"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/xingtu-v3/gauthor-author-business-card-info', {'oAuthorId': '6870161898013196295'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/xingtu-v3/gauthor-author-business-card-info", {
  "oAuthorId": "6870161898013196295"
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
	result, err := c.Run(ctx, "douyin/xingtu-v3/gauthor-author-business-card-info", sandbase.Params{
		"oAuthorId": "6870161898013196295",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/xingtu-v3/gauthor-author-business-card-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `oAuthorId` | string | yes | Author's unique ID.  |

## Details

Returns the business-card profile for one creator on Douyin Creator Marketplace (Xingtu). The only input is the creator's author ID in `oAuthorId`. The response in this example holds the creator's self-introduction text.

### Use cases

- Read a creator's self-introduction before you send a campaign invitation.
- Check that an author ID returns a business card before you pull deeper data on that creator.
- Store the self-introduction next to a creator shortlist for your outreach team.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/xingtu-v3/gauthor-author-business-card-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"oAuthorId": "6870161898013196295"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `oAuthorId` | string | Yes | Author's unique ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base_resp": {
    "status_code": 0,
    "status_message": "Success"
  },
  "self_intro": "我用心，你放心"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `self_intro` | The creator's self-introduction text on the business card. The example value is a short Chinese slogan. |
| `base_resp.status_code` | Result code of the call. `0` means the call succeeded. |
| `base_resp.status_message` | Text status for the call, such as `Success`. |

### Notes

- Pass the creator's ID as the string `oAuthorId`, for example `6870161898013196295`. If you do not have it, find creators with [Douyin Xingtu Creator Search](/apis/douyin/xingtu-v3/gsearch-search-for-author-square).
- The example response has only `self_intro` and `base_resp`. For more profile data, call [Douyin Xingtu Creator Profile](/apis/douyin/xingtu-v3/author-author-base-info).
- Check `base_resp.status_code` before you read `self_intro`.

### Pricing

$0.021429 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/xingtu-v3/gauthor-author-business-card-info.json`](../../../../catalog/models/douyin/xingtu-v3/gauthor-author-business-card-info.json) · Store page: https://www.sandbase.ai/model/douyin/xingtu-v3/gauthor-author-business-card-info
