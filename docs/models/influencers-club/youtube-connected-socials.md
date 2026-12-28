# Influencers.club Youtube Connected Socials API: pricing, parameters and code examples

`influencers-club/youtube-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fyoutube-connected-socials#inspect)

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fyoutube-connected-socials#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fyoutube-connected-socials#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/youtube-connected-socials", "url": "https://www.youtube.com/@mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/youtube-connected-socials', {'url': 'https://www.youtube.com/@mkbhd'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/youtube-connected-socials", {
  "url": "https://www.youtube.com/@mkbhd"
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
	result, err := c.Run(ctx, "influencers-club/youtube-connected-socials", sandbase.Params{
		"url": "https://www.youtube.com/@mkbhd",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/youtube-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported.  |

## Details

This API retrieves cross-platform social media accounts linked to a given YouTube creator. It accepts a canonical YouTube channel URL and returns an array of matched creator profiles across platforms such as Instagram, TikTok, and YouTube. Each profile entry includes metrics like follower counts, engagement rates, account flags, and bio links.

### Use cases

- Discover a YouTube creator's active accounts on Instagram and TikTok for cross-platform campaign outreach.
- Verify whether a YouTube creator has verified or creator-tier profiles across other networks.
- Aggregate total follower footprints across multiple social channels starting from a YouTube handle.
- Extract verified external links and bios associated with a creator across different platforms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/youtube-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/@mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube profile URL, such as https://www.youtube.com/@mkbhd. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 1.7000000476837158,
      "follower_count": 5296142,
      "full_name": "Marques Brownlee",
      "gender": null,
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
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/CDC73uwB-J57j1YKCRC1eTq5i8QW4xmPydvFCH-B1v6z1SYBWo0_lrd6dBAGzhvoDp6PmR87oa8voMHk159F1Q7iPS3Cn2Jqb7SIH6WtR6mx...",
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
| `result[]` | List of social media accounts associated with the specified YouTube creator. |
| `result[].platform` | The social network where the matched account resides, such as 'youtube', 'instagram', or 'tiktok'. |
| `result[].username` | The platform-specific handle or screen name for the profile. |
| `result[].user_id` | The unique internal identifier or platform channel ID for the creator. |
| `result[].follower_count` | The total number of followers or subscribers for the account as an integer. |
| `result[].engagement_percent` | The profile's engagement rate represented as a percentage floating-point value. |
| `result[].is_verified` | A boolean indicating whether the profile holds verified status on that platform. |
| `result[].has_brand_deals` | A boolean indicating whether the account has detected commercial or sponsored content activity. |
| `result[].links_in_bio[]` | Array of external URLs extracted from the profile's biography or bio link fields. |
| `result[].location` | The self-reported or detected geographical location of the creator, such as city, state, and country. |

### Notes

- The input `url` must be a canonical YouTube profile or channel URL (e.g., `https://www.youtube.com/@mkbhd`); short URLs are not supported.
- Optional attributes like `gender` can be null depending on platform availability and detection.
- For broader profile metadata or deeper audience metrics on the main channel, refer to [influencers-club/youtube-creator-enrich](/apis/influencers-club/youtube-creator-enrich).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/youtube-connected-socials.json`](../../../catalog/models/influencers-club/youtube-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/youtube-connected-socials
