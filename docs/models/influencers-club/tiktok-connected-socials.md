# Influencers.club Tiktok Connected Socials API: pricing, parameters and code examples

`influencers-club/tiktok-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Ftiktok-connected-socials#inspect)

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Ftiktok-connected-socials#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Ftiktok-connected-socials#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/tiktok-connected-socials", "url": "https://www.tiktok.com/@mrbeast"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-connected-socials', {'url': 'https://www.tiktok.com/@mrbeast'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/tiktok-connected-socials", {
  "url": "https://www.tiktok.com/@mrbeast"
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
	result, err := c.Run(ctx, "influencers-club/tiktok-connected-socials", sandbase.Params{
		"url": "https://www.tiktok.com/@mrbeast",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported.  |

## Details

This API retrieves external social media profiles associated with a specified TikTok creator. It requires a single canonical TikTok profile URL as input. The response provides an array of connected accounts across various platforms along with account metrics and profile details.

### Use cases

- Discovering a TikTok creator's presence on other platforms such as YouTube and Instagram.
- Aggregating cross-platform follower counts and engagement metrics starting from a TikTok profile.
- Extracting external bio links and contact locations across an influencer's multi-platform footprint.
- Verifying creator identity and verification status across different social networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@mrbeast"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 1.090000033378601,
      "follower_count": 91248055,
      "full_name": "MrBeast",
      "gender": null,
      "has_brand_deals": true,
      "has_link_in_bio": true,
      "is_business": false,
      "is_creator": true,
      "is_verified": true,
      "links_in_bio": [
        "https://youtu.be/q6fgVVmdpgY?is=jR5lBXHINK-_dlRh"
      ],
      "location": "New York, United States",
      "platform": "instagram",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/kwVYdlHv38_dI_41Va8EQAmJPtuljfxjfcO-R18B-TsDI7TsCWCnoP7s-DI7oR7OA_yeExVWpgHhairMSxYtgHtIMlYOk2D-qx-eBKcapWOQ...",
      "speaking_language": "en",
      "url": "https://www.instagram.com/mrbeast",
      "user_id": "2278169415",
      "username": "mrbeast"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result[]` | A list of connected social profile records discovered for the TikTok creator. |
| `result[].platform` | The social network platform identifier, such as 'instagram', 'youtube', or 'tiktok'. |
| `result[].username` | The username or handle of the account on the target platform. |
| `result[].follower_count` | The total number of followers or subscribers for the account on that platform. |
| `result[].engagement_percent` | The calculated engagement rate percentage for the profile. |
| `result[].is_verified` | Boolean flag indicating whether the profile holds verified status on the platform. |
| `result[].links_in_bio[]` | List of destination URLs extracted from the profile's biography link section. |
| `result[].url` | The direct web URL pointing to the connected profile or channel. |
| `result[].user_id` | The platform-specific unique user or channel ID string. |

### Notes

- The 'url' parameter must be a full canonical TikTok profile URL (e.g., 'https://www.tiktok.com/@mrbeast'); short links are not supported.
- Optional fields such as 'gender' may return as null if not determined or publicly disclosed on the connected platform.
- This endpoint makes a single call without automatic enrichment; for detailed metrics on the primary profile, consider [influencers-club/tiktok-creator-enrich](/apis/influencers-club/tiktok-creator-enrich) or [influencers-club/creators-connected-socials](/apis/influencers-club/creators-connected-socials) for broader multi-platform lookups.
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-connected-socials.json`](../../../catalog/models/influencers-club/tiktok-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-connected-socials
