# Discord Server Profile API: pricing, parameters and code examples

`discord/server-info` · data API · Discord · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discord.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discord%2Fserver-info#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up public Discord server metadata and active member counts using an invite code, invite URL, or server ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fserver-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fserver-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/server-info", "invite": "midjourney"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discord/server-info', {'invite': 'midjourney'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discord/server-info", {
  "invite": "midjourney"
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
	result, err := c.Run(ctx, "discord/server-info", sandbase.Params{
		"invite": "midjourney",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discord/server-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `invite` | string | yes | An invite code such as midjourney, an invite link such as https://discord.gg/midjourney, or a 17 to 20 digit server ID (only for servers with the public widget on). Other forms are rejected before any charge.  |

## Details

This endpoint returns public metadata for a single Discord server, including member counts, verification status, community features, and the default landing channel. Provide an invite code, full invite URL, or a server ID to retrieve the server profile. A bare server ID requires the server to have its public widget enabled.

### Use cases

- Track community growth by monitoring total members and active online counts over time.
- Verify community authenticity by checking partner, verification, and discovery flags.
- Validate Discord invite links and retrieve preview assets before displaying them in an application.
- Audit server configuration such as boost levels, verification tiers, and active community features.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discord/server-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"invite": "midjourney"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `invite` | string | Yes | An invite code such as midjourney, an invite link such as https://discord.gg/midjourney, or a 17 to 20 digit server ID (only for servers with the public widget on). Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "server_info",
  "platform": "discord",
  "results": {
    "avatar_url": "https://cdn.discordapp.com/icons/662267976984297473/39128f6c9fc33f4c95a27d4c601ad7db.png",
    "banner_url": "https://cdn.discordapp.com/banners/662267976984297473/63249e6867f276efc07d32793b7b3b5a.png",
    "boost_count": 223,
    "boost_tier": 3,
    "channel_id": "999550150705954856",
    "channel_name": "getting-started",
    "collected_at": "2026-12-27T08:39:05+00:00",
    "description": "The official server for Midjourney, a text-to-image AI where your imagination is the only limit.",
    "features": [
      "INCREASED_THREAD_LIMIT"
    ],
    "id": "662267976984297473",
    "invite_code": "midjourney",
    "is_discoverable": true,
    "is_partnered": false,
    "is_verified": true,
    "member_count": 18006980,
    "name": "Midjourney",
    "nsfw_level": 2,
    "online_count": 484925,
    "platform": "discord",
    "splash_url": "https://cdn.discordapp.com/splashes/662267976984297473/4798759e115d2500fef16347d578729a.png",
    "url": "https://discord.gg/midjourney",
    "vanity_code": "midjourney",
    "verification_level": 1
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numerical identifier of the Discord server. |
| `results.name` | The public display name of the server. |
| `results.description` | The public text summary describing the server. |
| `results.member_count` | The total number of members in the server. |
| `results.online_count` | The number of members currently online in the server. |
| `results.features[]` | A string flag indicating an enabled community feature or tier perk on the server. |
| `results.boost_count` | The number of active server boosts. |
| `results.channel_id` | The identifier of the specific channel targeted by the invite. |

### Notes

- Accepts a raw invite code, a complete discord.gg URL, or a 17 to 20 digit server ID.
- Using a bare server ID functions only if the server has enabled its public widget setting.
- Temporary invites include an expires_at timestamp that is absent on permanent invites.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discord/server-info.json`](../../../catalog/models/discord/server-info.json) · Store page: https://www.sandbase.ai/model/discord/server-info
