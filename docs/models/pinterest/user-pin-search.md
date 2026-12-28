# Pinterest Account Pin Search API: pricing, parameters and code examples

`pinterest/user-pin-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-pin-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search for pins saved by a specific Pinterest user matching a keyword query.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-pin-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-pin-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-pin-search", "username": "sephora", "keyword": "lipstick"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-pin-search', {'username': 'sephora', 'keyword': 'lipstick'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-pin-search", {
  "username": "sephora",
  "keyword": "lipstick"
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
	result, err := c.Run(ctx, "pinterest/user-pin-search", sandbase.Params{
		"username": "sephora",
		"keyword": "lipstick",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-pin-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search the account's Pins for, up to 100 characters.  |
| `board_id` | string |  | Optional, to search one board only: the board's numeric ID (the board_id of a Pin or board row).  |
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns pins matching a keyword query from a specified Pinterest profile. It requires an account username and search terms, with an optional board identifier to restrict search scope to a single board.

### Use cases

- Find specific product pins within a brand's profile.
- Monitor topical content saved by competitor accounts.
- Audit an account's catalog for target keywords.
- Retrieve pins from a designated board matching specific search terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-pin-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "sephora", "keyword": "lipstick"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |
| `keyword` | string | Yes | Words to search the account's Pins for, up to 100 characters. |
| `board_id` | string | No | Optional, to search one board only: the board's numeric ID (the board_id of a Pin or board row). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_pin_search",
  "count": 24,
  "next_page_token": "pt1._UdAatvWbI8czcmqRwVaA6zx7ad1fX9_1I5MACCSid1z_ChJffLntd4PwE3aJJfrsU9gAY8eslzh8_yh044UDC1Pf9rWn37NHQz7X0ZvE_P5AL06QWycKtCjnQ52nl8K5_HDDN5JW1OHL3vV3k5n3vahf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:05+00:00",
      "comment_count": 0,
      "external_link": "https://www.sephora.com/product/mattetrance-lipstick-P421813?skuId=2111490&om_mmc=paid_social_Pinterest_DPA",
      "height": 1200,
      "id": "4608730649917084480",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/c0/a5/55/c0a555f72a52894e62a63882020a1c6a.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/c0/a5/55/c0a555f72a52894e62a63882020a1c6a.jpg"
      ],
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-11-26T07:07:45+00:00",
      "rank": 1,
      "repin_count": 0,
      "source_domain": "sephora.com",
      "text": "Description : Un rouge à lèvres hautement pigmenté qui orne vos lèvres d’un léger voile de couleur pour un fini mat et moderne. Type de formule : Rouge à lèv...",
      "title": "PAT McGRATH LABS Rouge à lèvres MatteTrance 0.14 oz/ 4 g",
      "url": "https://www.pinterest.com/pin/4608730649917084480/",
      "width": 1200
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the pin. |
| `results[].title` | Title or headline of the pin. |
| `results[].text` | Description text displayed with the pin. |
| `results[].url` | Web URL to the pin on Pinterest. |
| `results[].external_link` | Outbound destination URL attached to the pin. |
| `results[].image_url` | Direct link to the main pin image. |
| `results[].repin_count` | Number of times users have saved or repinned this item. |
| `results[].posted_at` | Timestamp indicating when the pin was added. |
| `next_page_token` | Token to pass in subsequent requests to retrieve the next page of results. |

### Notes

- The username parameter accepts handles with or without a leading @ symbol, but full profile URLs are not supported.
- The keyword query accepts strings up to 100 characters.
- Pass the next_page_token value into the page_token parameter to navigate through paginated results.
- Provide a numeric board_id to scope the search to a single board.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-pin-search.json`](../../../catalog/models/pinterest/user-pin-search.json) · Store page: https://www.sandbase.ai/model/pinterest/user-pin-search
