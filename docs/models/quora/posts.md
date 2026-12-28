# Quora Post Search API: pricing, parameters and code examples

`quora/posts` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Fposts#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Quora posts by keyword and retrieve matching posts with engagement metrics, author metadata, and content snippets.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fposts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fposts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/posts", "keyword": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/posts', {'keyword': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/posts", {
  "keyword": "programming"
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
	result, err := c.Run(ctx, "quora/posts", sandbase.Params{
		"keyword": "programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/quora/posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint searches Quora posts matching a specified keyword query. It returns post text, author details, timestamps, URLs, and engagement statistics such as comment, upvote, and share counts. Requests accept search terms, date window filters, pagination tokens, and limit counts.

### Use cases

- Track brand mentions and discussions occurring across Quora spaces and user profiles.
- Collect user feedback and community opinions on specific software tools or industry topics.
- Monitor engagement metrics like upvotes and shares for trending posts in target niches.
- Gather user-generated discussion text to build dataset corpora for sentiment analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL. |
| `date_range` | string | No | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and past_year_last_12_months. Right now windows shorter than a year, and any window on questions, can't be fetched: the call returns an error at once and isn't charged, so call again without it. Setting this parameter overrides any legacy time_filter values. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "posts",
  "count": 20,
  "next_page_token": "pt1.Y2TiVIsTMDIS-qaOhd_VG2xvpW22ZCWegkhWisufHR_4Ev-LjE0ShZxT3N9Uv8tp8oltlYhWrLlTAErUckcXRBUKPc_XrOSfB2Yz-e54qmD6k77VvIp9OygnG3ryDunT_pqcIcErQcVIwd2CMFOc6-7AL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "author_name": "Guzman Safon",
      "author_url": "https://www.quora.com/profile/Guzman-Safon",
      "comment_count": 164,
      "platform": "quora",
      "posted_at": "2021-03-18T02:13:00.147000+00:00",
      "share_count": 11,
      "space_name": "Python Programming",
      "text": "Python is dying 😢",
      "type": "post",
      "upvote_count": 998,
      "url": "https://python-programming.quora.com/Is-Python-being-phased-out-in-enterprise-applications"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The token used to retrieve the subsequent page of search results. |
| `results[].author_name` | The display name of the user who posted the item. |
| `results[].author_url` | The direct URL to the author's Quora profile. |
| `results[].comment_count` | The total number of comments left on the post. |
| `results[].posted_at` | The ISO 8601 timestamp when the post appeared on the platform. |
| `results[].share_count` | The total count of shares the post received. |
| `results[].space_name` | The name of the Quora Space hosting the post, if applicable. |
| `results[].text` | The text content or excerpt of the post. |
| `results[].upvote_count` | The total number of upvotes registered on the post. |
| `results[].url` | The direct URL to the post. |

### Notes

- The keyword parameter is required to search across Quora post content.
- The limit parameter controls the number of results, accepting values from 1 to 200 with a default of 20.
- Pagination uses next_page_token, which remains valid for 24 hours and must be passed as page_token on subsequent requests.
- Time filters shorter than a year currently trigger an error and should be omitted.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/posts.json`](../../../catalog/models/quora/posts.json) · Store page: https://www.sandbase.ai/model/quora/posts
