# Discord Server Details from Invite API: pricing, parameters and code examples

`discord/server` · data API · Discord · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discord.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discord%2Fserver#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve public server metadata, member counts, and invite channel information using a Discord invite link or code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fserver#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discord%2Fserver#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/server", "invite": "discord.gg/limewire"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discord/server', {'invite': 'discord.gg/limewire'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discord/server", {
  "invite": "discord.gg/limewire"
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
	result, err := c.Run(ctx, "discord/server", sandbase.Params{
		"invite": "discord.gg/limewire",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discord/server` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Provides a compatibility alias for the invite parameter that accepts a full Discord invite link. The request must still pass the required invite parameter; channel message links are not accepted as valid invites.  |
| `code` | string |  | Accepts the invite code segment from an invite link as a compatibility alias for the invite parameter. The request must still pass the required invite parameter; this field does not accept verification codes, bot…  |
| `invite` | string | yes | Identifies a target server using a raw invite code or full URL format (discord.gg/<code> or discord.com/invite/<code>). The server action reads public metadata attached to the invite without joining the server; expired…  |

## Details

This endpoint returns public metadata for a Discord guild, including total member counts, online users, verification levels, and target channel details. Requests require a Discord invite code or full invite URL. The lookup inspects the invite metadata without joining the server.

### Use cases

- Track Discord community size by recording total members and active online counts over time.
- Verify that a community invite link remains active before showing it in a public directory.
- Fetch server branding assets such as icons and banner images for external community profiles.
- Check guild security settings including NSFW flags and verification requirements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discord/server" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"invite": "discord.gg/limewire"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `invite` | string | Yes | Identifies a target server using a raw invite code or full URL format (discord.gg/<code> or discord.com/invite/<code>). The server action reads public metadata attached to the invite without joining the server; expired or invalid invites do not prove a server is non-existent. |
| `code` | string | No | Accepts the invite code segment from an invite link as a compatibility alias for the invite parameter. The request must still pass the required invite parameter; this field does not accept verification codes, bot tokens, or server IDs. |
| `url` | string | No | Provides a compatibility alias for the invite parameter that accepts a full Discord invite link. The request must still pass the required invite parameter; channel message links are not accepted as valid invites. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "server",
  "platform": "discord",
  "results": {
    "banner_url": "https://cdn.discordapp.com/banners/1046979304547954728/d16ea54ee56246388b498ee9256de5ed.png",
    "boost_count": 8,
    "channel_name": "📢︱updates",
    "channel_type": "ANNOUNCEMENT",
    "icon_url": "https://cdn.discordapp.com/icons/1046979304547954728/bbe5d6097255431300cfc18dd629b876.png",
    "id": "1046979304547954728",
    "invite_code": "limewire",
    "member_count": 1905300,
    "name": "LimeWire",
    "nsfw_level": "DEFAULT",
    "online_count": 24181,
    "platform": "discord",
    "text": "The new LimeWire",
    "url": "https://discord.gg/limewire",
    "vanity_url_code": "limewire",
    "verification_level": "LOW"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numerical identifier of the Discord server. |
| `results.name` | Display name of the Discord server. |
| `results.member_count` | Total count of members registered in the server. |
| `results.online_count` | Number of server members currently online. |
| `results.boost_count` | Total number of active server boosts. |
| `results.channel_name` | Name of the channel tied to the invite. |
| `results.channel_type` | Channel classification such as ANNOUNCEMENT or text. |
| `results.icon_url` | Direct URL to the server icon image. |
| `results.verification_level` | Minimum account verification level required to participate in the server. |

### Notes

- Accepts either raw invite codes or full URLs such as discord.gg/<code> and discord.com/invite/<code>.
- Expired or invalid invite codes return no data, but an invalid invite does not confirm that the server was deleted.
- Fields such as channel_type, inviter_username, and inviter_name may be absent depending on server privacy and invite configuration.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discord/server.json`](../../../catalog/models/discord/server.json) · Store page: https://www.sandbase.ai/model/discord/server
