# Influencers.club Instagram Connected Socials API: pricing, parameters and code examples

`influencers-club/instagram-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Finstagram-connected-socials#inspect)

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Finstagram-connected-socials#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Finstagram-connected-socials#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/instagram-connected-socials", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/instagram-connected-socials', {'url': 'https://www.instagram.com/mkbhd'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/instagram-connected-socials", {
  "url": "https://www.instagram.com/mkbhd"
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
	result, err := c.Run(ctx, "influencers-club/instagram-connected-socials", sandbase.Params{
		"url": "https://www.instagram.com/mkbhd",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/instagram-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported.  |

## Details

The Influencers.club Instagram Connected Socials API returns an array of verified social media profiles associated with a specified creator across multiple platforms such as YouTube and TikTok. It requires a single canonical Instagram profile URL as input. The returned data includes core profile metrics, verification flags, and bio links for each connected account.

### Use cases

- Discover cross-platform social profiles belonging to an Instagram creator.
- Compare follower counts and engagement rates across an influencer's connected accounts.
- Extract outbound bio links and listed locations for creator identity verification.
- Identify creator account types, verification statuses, and brand deal participation across platforms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/instagram-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 1.7000000476837158,
      "follower_count": 5296142,
      "full_name": "Marques Brownlee",
      "gender": "male",
      "has_brand_deals": true,
      "has_link_in_bio": false,
      "is_business": false,
      "is_creator": true,
      "is_verified": true,
      "links_in_bio": [
        "http://youtube.com/MKBHD"
      ],
      "location": "New York City, New York, United States",
      "platform": "instagram",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/vIA8uP3QRmoMV2w0ZM3OlG8A5iW-45EHFzVikiL0TYJUWYpL7n_BQ2Du_xa3q8Pvxj_TSajdIZZ7UyyfcUOV5P6kadGdnYNv0prSEXFqhV7S...",
      "speaking_language": "en",
      "url": "https://www.instagram.com/mkbhd",
      "user_id": "28943446",
      "username": "mkbhd"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result[]` | An array of connected social profile records discovered for the creator. |
| `result[].platform` | The name of the social platform where the account exists, such as 'instagram', 'youtube', or 'tiktok'. |
| `result[].url` | The canonical URL linking to the creator's profile on the specified platform. |
| `result[].follower_count` | The total number of followers or subscribers for the account as an integer. |
| `result[].engagement_percent` | The calculated audience engagement rate for the account expressed as a percentage float. |
| `result[].is_verified` | A boolean indicating whether the profile has a verified badge on that platform. |
| `result[].has_brand_deals` | A boolean indicating whether sponsored content or commercial partnerships were detected on the account. |
| `result[].links_in_bio[]` | A list of external web URLs extracted from the account's biography. |
| `result[].user_id` | The platform-specific unique identifier string for the account. |
| `result[].speaking_language` | The two-letter ISO language code representing the primary language spoken or used by the creator. |

### Notes

- The input url must be a full canonical Instagram profile URL; short URLs are not supported.
- Optional attributes like gender may return null if the data cannot be determined for a specific platform.
- For deeper metrics and audience analysis on an Instagram profile, use the [influencers-club/instagram-creator-enrich](/apis/influencers-club/instagram-creator-enrich) endpoint.
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-connected-socials.json`](../../../catalog/models/influencers-club/instagram-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-connected-socials
