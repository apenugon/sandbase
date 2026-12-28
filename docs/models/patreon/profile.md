# Patreon Creator Details API: pricing, parameters and code examples

`patreon/profile` · data API · Patreon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/patreon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=patreon%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up public Patreon creator profile details using a creator handle, username slug, or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=patreon%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patreon/profile", "username": "kurzgesagt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('patreon/profile', {'username': 'kurzgesagt'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("patreon/profile", {
  "username": "kurzgesagt"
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
	result, err := c.Run(ctx, "patreon/profile", sandbase.Params{
		"username": "kurzgesagt",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/patreon/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the creator vanity slug for the profile and user_posts actions. Accepts @slug, a raw handle, or a Patreon URL containing /c/slug. Only retrieves public creator profile information, tier structures, and public…  |

## Details

Returns public metadata for a Patreon creator page, including channel name, summary, post count, and campaign settings. It requires a creator handle, vanity slug, or full profile link. The endpoint delivers public campaign information without accessing gated patron content.

### Use cases

- Verify creator identities and public profiles when onboarding influencers.
- Display Patreon campaign summaries on external creator directory pages.
- Monitor total public post volume across different creator accounts.
- Check campaign settings such as billing frequency and adult content flags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/patreon/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "kurzgesagt"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the creator vanity slug for the profile and user_posts actions. Accepts @slug, a raw handle, or a Patreon URL containing /c/slug. Only retrieves public creator profile information, tier structures, and public posts, without accessing gated subscriber-only content. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "patreon",
  "results": {
    "avatar_url": "https://c10.patreonusercontent.com/4/patreon-media/p/campaign/73401/a290f30a993d4c52b21f551a2639ddf0/eyJ3Ijo2MjB9/1.jpeg?token-hash=iZF8gIV7Syu9mw8hRPVFGbKHA...",
    "cover_url": "https://c10.patreonusercontent.com/4/patreon-media/p/campaign/73401/e648561d635d45e7abf9a3cb68098e83/eyJ3IjoxOTIwLCJ3ZSI6MX0%3D/1.png?token-hash=No0AMEa3qQtV...",
    "creation_name": "Creating Science Animation Videos",
    "currency": "USD",
    "id": "73401",
    "is_monthly": true,
    "is_nsfw": false,
    "name": "Kurzgesagt – In a Nutshell",
    "platform": "patreon",
    "post_count": 545,
    "published_at": "2013-08-30T16:09:54+00:00",
    "summary": "Hello! We are kurzgesagt, one of the largest sciency channels on YouTube. We believe that nothing is boring if you tell a good story and we try to tell these...",
    "url": "https://www.patreon.com/Kurzgesagt",
    "vanity": "Kurzgesagt"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique campaign identifier for the creator. |
| `results.name` | Display name of the creator or channel. |
| `results.vanity` | Custom username slug used in the profile URL. |
| `results.creation_name` | Description of what the creator produces. |
| `results.summary` | Biography text and campaign overview provided by the creator. |
| `results.post_count` | Total number of posts on the campaign. |
| `results.is_monthly` | Boolean flag indicating whether the campaign charges on a monthly cycle. |
| `results.is_nsfw` | Boolean flag indicating whether the profile contains adult material. |
| `results.published_at` | Timestamp when the campaign first became publicly accessible. |

### Notes

- Accepts a raw handle, a slug with an @ prefix, or a full Patreon URL containing /c/slug.
- Only public profile data and tier structures are returned; member-only posts are not included.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/patreon/profile.json`](../../../catalog/models/patreon/profile.json) · Store page: https://www.sandbase.ai/model/patreon/profile
