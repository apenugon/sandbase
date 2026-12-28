# Influencers.club Twitch Connected Socials API: pricing, parameters and code examples

`influencers-club/twitch-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Ftwitch-connected-socials#inspect)

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Ftwitch-connected-socials#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Ftwitch-connected-socials#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/twitch-connected-socials", "url": "https://www.twitch.tv/ninja"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/twitch-connected-socials', {'url': 'https://www.twitch.tv/ninja'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/twitch-connected-socials", {
  "url": "https://www.twitch.tv/ninja"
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
	result, err := c.Run(ctx, "influencers-club/twitch-connected-socials", sandbase.Params{
		"url": "https://www.twitch.tv/ninja",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/twitch-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Twitch profile URL, such as https://www.twitch.tv/ninja. Short links are unsupported.  |

## Details

This API retrieves external social media profiles associated with a given Twitch creator. It accepts a single canonical Twitch profile URL and returns connected accounts across platforms like Instagram, YouTube, and TikTok. Each entry includes account metrics, verification status, and profile URLs.

### Use cases

- Cross-platform creator identification starting from a Twitch streamer channel.
- Evaluating aggregate follower footprint and engagement rates across different social networks.
- Detecting external monetization signals, such as active brand deals or commercial links in bio.
- Resolving third-party user IDs and profile URLs for downstream creator data ingestion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/twitch-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.twitch.tv/ninja"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Twitch profile URL, such as https://www.twitch.tv/ninja. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 0.029999999329447746,
      "follower_count": 11233072,
      "full_name": "Tyler “Ninja” Blevins",
      "gender": null,
      "has_brand_deals": true,
      "has_link_in_bio": false,
      "is_business": false,
      "is_creator": true,
      "is_verified": true,
      "links_in_bio": [
        "https://teamninja.com"
      ],
      "location": "Knoxville, Tennessee, United States",
      "platform": "instagram",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/X5OAPPDDZ2XuGb6SVV7fsoqvH1fb_LjOMgpdW1GJieU6uuspsBQCOHz1dLjT4cAHuoknP9Vi_UOx4tRSSg4CpJaafnXTMKwT7GvRgyYhSVaJ...",
      "speaking_language": "en",
      "url": "https://www.instagram.com/ninja",
      "user_id": "2077685663",
      "username": "ninja"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result[].platform` | The name of the connected social network, such as instagram, youtube, or tiktok. |
| `result[].url` | The canonical URL to the creator's profile on the connected platform. |
| `result[].user_id` | The platform-specific unique user identifier string. |
| `result[].follower_count` | The total number of followers on the connected profile as an integer. |
| `result[].engagement_percent` | The average engagement rate on the connected platform represented as a percentage float. |
| `result[].is_verified` | Boolean indicator of whether the account holds verified status on that platform. |
| `result[].has_brand_deals` | Boolean indicating whether sponsored content or brand partnerships have been detected on the profile. |
| `result[].links_in_bio[]` | An array of external destination URLs extracted from the creator's profile biography. |
| `result[].speaking_language` | Two-letter ISO language code identifying the primary language used by the creator. |

### Notes

- The input `url` must be a canonical Twitch profile URL (e.g., `https://www.twitch.tv/ninja`); short links and redirects are unsupported.
- Optional profile attributes like `gender` may return `null` if unpopulated or unavailable.
- To analyze the channel's native Twitch streaming metrics directly, use [twitch-creator-enrich](/apis/influencers-club/twitch-creator-enrich), or query other networks via [creators-connected-socials](/apis/influencers-club/creators-connected-socials).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/twitch-connected-socials.json`](../../../catalog/models/influencers-club/twitch-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/twitch-connected-socials
