# Weibo Account Background and Verification API: pricing, parameters and code examples

`weibo/user-about` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fuser-about#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get biographical, background, and verification details for a Weibo user using their unique ID or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fuser-about#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fuser-about#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/user-about", "user_id": "1749127163"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/user-about', {'user_id': '1749127163'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/user-about", {
  "user_id": "1749127163"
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
	result, err := c.Run(ctx, "weibo/user-about", sandbase.Params{
		"user_id": "1749127163",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/user-about` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | Numeric Weibo UID, or a profile link containing /u/<UID>. Nicknames are not accepted; find the UID with user_search first. Use profile for the display name and follower count.  |

## Details

This endpoint returns background information for a specified Weibo account, including registration date, education, workplace, credit rating, and verification status. It requires a numeric user ID or a profile link containing the UID path.

### Use cases

- Verify official credentials and employment claims of influential accounts.
- Extract educational background and corporate affiliations for executive research.
- Check account age and credit standing to assess profile credibility.
- Collect verification reasons and activity tags for creator vetting databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/user-about" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "1749127163"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Numeric Weibo UID, or a profile link containing /u/<UID>. Nicknames are not accepted; find the UID with user_search first. Use profile for the display name and follower count. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_about",
  "platform": "weibo",
  "results": {
    "bio": "小米董事长，金山软件董事长。业余爱好是天使投资。",
    "company": "金山软件",
    "credit_level": "阳光信用极好",
    "gender": "male",
    "joined_at": "2010-05-31T15:07:59+00:00",
    "labels": [
      "V指数 财经 79.72分"
    ],
    "platform": "weibo",
    "school": "武汉大学",
    "url": "https://weibo.com/u/1749127163",
    "user_id": "1749127163",
    "verified_reason": "小米创办人，董事长兼CEO；金山软件董事长；天使投资人。"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.user_id` | Unique numeric identifier of the account. |
| `results.bio` | Self-description text listed on the profile. |
| `results.company` | Employer or corporate affiliation associated with the account. |
| `results.school` | Educational institution associated with the account. |
| `results.credit_level` | Credit and trust standing rating on the platform. |
| `results.gender` | Gender specified for the user profile. |
| `results.joined_at` | Account registration timestamp in ISO 8601 format. |
| `results.labels[]` | Performance tags, engagement summaries, and category badges assigned to the account. |
| `results.verified_reason` | Official reason provided for the verified status of the user. |

### Notes

- Input requires a numeric UID or a profile URL with the /u/<UID> structure; nicknames are not supported.
- Display names and follower counts are omitted from this response and must be queried separately.
- Optional profile attributes like school or company may be absent if the user has not provided them.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/user-about.json`](../../../catalog/models/weibo/user-about.json) · Store page: https://www.sandbase.ai/model/weibo/user-about
