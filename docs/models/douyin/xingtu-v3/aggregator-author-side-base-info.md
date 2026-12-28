# Douyin Xingtu Creator Side Base Info API: pricing, parameters and code examples

`douyin/xingtu-v3/aggregator-author-side-base-info` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fxingtu-v3%2Faggregator-author-side-base-info#inspect)

**Price:** $0.021429 per call · **Modes:** sync

Get the Douyin Creator Marketplace (Xingtu) side-card baseline information for a specified creator. Use it to review a creator's marketplace overview during shortlisting.

## Pricing

- **$0.021429 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu-v3%2Faggregator-author-side-base-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fxingtu-v3%2Faggregator-author-side-base-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/xingtu-v3/aggregator-author-side-base-info", "oAuthorId": "6870161898013196295"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/xingtu-v3/aggregator-author-side-base-info', {'oAuthorId': '6870161898013196295'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/xingtu-v3/aggregator-author-side-base-info", {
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
	result, err := c.Run(ctx, "douyin/xingtu-v3/aggregator-author-side-base-info", sandbase.Params{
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

Same call via the path form: `POST /v1/api/douyin/xingtu-v3/aggregator-author-side-base-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `oAuthorId` | string | yes | Author's unique ID.  |

## Details

Returns a short baseline summary for one creator in the Douyin Creator Marketplace (Xingtu). The request needs the creator's ID in `oAuthorId`. The response in this example holds a 30-day follower growth rate and a status block.

### Use cases

- Compare the 30-day follower growth of several shortlisted creators before you request deeper reports.
- Flag creators whose follower base has stalled or shrunk recently.
- Add a quick growth figure to a creator screening sheet.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/xingtu-v3/aggregator-author-side-base-info" \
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
    "status_message": ""
  },
  "fans_growth_rate_30d": "0.004290767299658834"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `fans_growth_rate_30d` | Follower growth rate for the creator over the last 30 days. It arrives as a decimal string, for example `0.00429...`. The key name does not show whether this is a fraction or a percent, so check against a known creator before you display it. |
| `base_resp.status_code` | Result code of the call. `0` in the sample response. |
| `base_resp.status_message` | Text message that goes with the status code. It is an empty string in the sample response. |

### Notes

- Pass the creator's Xingtu author ID as `oAuthorId`, a numeric string such as `6870161898013196295`.
- Parse `fans_growth_rate_30d` as a number, since the API returns it as a string.
- For the daily follower trend behind this figure, call [Douyin Xingtu Follower Growth Trend](/apis/douyin/xingtu-v3/data-sp-author-daily-fans).
- For the creator's profile details, call [Douyin Xingtu Creator Profile](/apis/douyin/xingtu-v3/author-author-base-info).

### Pricing

$0.021429 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/xingtu-v3/aggregator-author-side-base-info.json`](../../../../catalog/models/douyin/xingtu-v3/aggregator-author-side-base-info.json) · Store page: https://www.sandbase.ai/model/douyin/xingtu-v3/aggregator-author-side-base-info
