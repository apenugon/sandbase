# Dailymotion User Playlists API: pricing, parameters and code examples

`dailymotion/user-playlists` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fuser-playlists#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public playlists for a designated Dailymotion user using their profile URL, username, or channel ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fuser-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fuser-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/user-playlists", "url": "https://www.dailymotion.com/x6vxt86"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/user-playlists', {'url': 'https://www.dailymotion.com/x6vxt86'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/user-playlists", {
  "url": "https://www.dailymotion.com/x6vxt86"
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
	result, err := c.Run(ctx, "dailymotion/user-playlists", sandbase.Params{
		"url": "https://www.dailymotion.com/x6vxt86",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/user-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A profile link such as https://www.dailymotion.com/euronews, or just the username or channel_id.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public playlists belonging to a single Dailymotion channel, sorted from newest to oldest. It accepts a profile URL, channel ID, or username as input. Results are paginated, returning up to 20 items per call.

### Use cases

- Cataloging all curated video playlists from a target content creator.
- Monitoring playlist additions from verified news organizations.
- Indexing playlist URLs for video collection aggregators.
- Auditing channel structure across public Dailymotion accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/user-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/x6vxt86"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A profile link such as https://www.dailymotion.com/euronews, or just the username or channel_id. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_playlists",
  "count": 0,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "dailymotion",
  "refund": {
    "credits": 276,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier of the API action executed. |
| `count` | Number of playlists returned in the current page. |
| `next_page_token` | Cursor token to request the next page of results, or null if no further pages exist. |
| `pagination.has_more` | Boolean indicating whether additional pages of results are available. |
| `pagination.page` | Current page number of the returned dataset. |
| `pagination.stop_reason` | Reason the pagination sequence finished. |
| `platform` | Target media platform name. |

### Notes

- The url field accepts a full profile link, a channel ID, or a standalone username.
- Results return up to 20 playlists per page, ordered newest first.
- To retrieve the next page, pass the next_page_token value into the page_token parameter.
- When a user has no public playlists, count returns 0 and results is an empty array.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/user-playlists.json`](../../../catalog/models/dailymotion/user-playlists.json) · Store page: https://www.sandbase.ai/model/dailymotion/user-playlists
