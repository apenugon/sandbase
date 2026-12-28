# Facebook Profile API: pricing, parameters and code examples

`facebook/profile` · data API · Facebook · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/facebook.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=facebook%2Fprofile#inspect)

**Price:** about $0.0012 per call · **Modes:** sync

Fetch a Facebook page's public profile (likes, followers, category, about) by URL or handle.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=facebook%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=facebook%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "facebook/profile", "url": "https://www.facebook.com/nike"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('facebook/profile', {'url': 'https://www.facebook.com/nike'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("facebook/profile", {
  "url": "https://www.facebook.com/nike"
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
	result, err := c.Run(ctx, "facebook/profile", sandbase.Params{
		"url": "https://www.facebook.com/nike",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/facebook/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Full Facebook page URL.  |
| `handle` | string |  | Facebook page handle/username.  |

## Details

Returns the public profile of a Facebook page, including its name, category, like and follower counts, contact details and ad status. It needs either a full page `url` or a page `handle`.

### Use cases

- Compare the `likes` and `followers` counts of competing brand pages.
- Check whether a brand is running ads on Facebook before you pull its ads.
- Collect the website and phone number listed on a business page for a lead list.
- Resolve a page URL to its numeric `id` and `adLibraryPageId` for use in other lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/facebook/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/nike"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Facebook page handle/username. |
| `url` | string | No | Full Facebook page URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "about": "",
    "adLibraryPageId": "15087023444",
    "adStatus": "This Page is currently running ads.",
    "avatarUrl": "https://scontent-ord5-1.xx.fbcdn.net/v/t39.30808-1/284964043_10159903868513445_7…",
    "category": "Sportswear Store",
    "coverPhotoUrl": "https://scontent-ord5-2.xx.fbcdn.net/v/t39.30808-6/285211224_10159903868008445_5…",
    "createdUtc": 1211328000,
    "followers": 39000000,
    "id": "100044541544829",
    "likes": 39488396,
    "name": "Nike",
    "pageActive": false
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.name` | Display name of the page. |
| `data.id` | Numeric ID of the page. |
| `data.category` | Category label of the page, for example `Sportswear Store`. |
| `data.likes / data.followers` | Number of likes and number of followers the page has. |
| `data.talkingAboutCount` | Count of people talking about the page, as reported on the page. |
| `data.adStatus` | Text that says whether the page is currently running ads. |
| `data.adLibraryPageId` | ID of the page in the Facebook ad library. Use it to look up the page's ads. |
| `data.createdUtc` | Page creation time as a Unix timestamp in seconds (UTC). |
| `data.website / data.phone` | Website and phone number listed on the page. |
| `data.avatarUrl / data.coverPhotoUrl` | Image URLs for the page's profile picture and cover photo. |

### Notes

- Send either `url` or `handle`. The example request uses `url`.
- Check `found` first. A lookup that finds no page returns `found: false`.
- `about` can be an empty string when the page has no description.
- To get a page's ads, call [Facebook Company Ads](/apis/facebook/company-ads). For recent posts, call [Facebook Get Profile Posts](/apis/facebook/profile-posts).

### Pricing

Billed at the actual cost of each call, about $0.0012 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/facebook/profile.json`](../../../catalog/models/facebook/profile.json) · Store page: https://www.sandbase.ai/model/facebook/profile
