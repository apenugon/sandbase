# Telegram Group Metadata API: pricing, parameters and code examples

`telegram/group` · data API · Telegram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/telegram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=telegram%2Fgroup#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up public group metadata, member counts, and configured administrator bots for a specified Telegram group.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fgroup#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fgroup#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "telegram/group", "username": "DatascienceChats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('telegram/group', {'username': 'DatascienceChats'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("telegram/group", {
  "username": "DatascienceChats"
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
	result, err := c.Run(ctx, "telegram/group", sandbase.Params{
		"username": "DatascienceChats",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/telegram/group` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the target public channel or group using formats such as name, @name, t.me/name, or t.me/s/name. Used by channel_posts and profile for public channels, group for public entity metadata, and members to…  |

## Details

This endpoint returns profile information and community statistics for public Telegram groups. It reports attributes such as member totals, online counts, forum mode status, and administrative bot handles. The request requires a target public group handle or link.

### Use cases

- Monitor community size and online member activity over time.
- Inspect automated management bots operating within a public group.
- Check whether a community utilizes forum topics.
- Extract group descriptions and profile information for directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/telegram/group" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "DatascienceChats"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the target public channel or group using formats such as name, @name, t.me/name, or t.me/s/name. Used by channel_posts and profile for public channels, group for public entity metadata, and members to retrieve visible group members; private invite links are not supported, and complete member lists are not guaranteed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group",
  "platform": "telegram",
  "results": {
    "admin_bots": [
      {
        "name": "Rose",
        "username": "MissRose_bot"
      }
    ],
    "created_at": "2018-07-17T09:08:12+00:00",
    "description": "Discussion community for DS, ML, IOT, AI, DEEP LEARNING and much more from Main Channel @kdnuggets and discuss @DatascienceChats",
    "id": "1296260008",
    "is_forum": true,
    "member_count": 12938,
    "online_count": 307,
    "platform": "telegram",
    "title": "Data Science,ML & AI Nugget Chats",
    "type": "supergroup",
    "url": "https://t.me/DatascienceChats",
    "username": "DatascienceChats"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numerical identifier for the group. |
| `results.title` | Public display name of the group. |
| `results.username` | Public handle of the group. |
| `results.description` | Text summary or bio displayed on the group profile. |
| `results.member_count` | Total count of registered group members. |
| `results.online_count` | Count of group members currently active online. |
| `results.is_forum` | Boolean flag showing whether the group has forum topics enabled. |
| `results.admin_bots[].username` | Handle of an automated bot with administrative privileges in the group. |
| `results.type` | Structural classification of the group, such as supergroup. |

### Notes

- Accepts inputs formatted as plain names, @name, t.me/name, or t.me/s/name.
- Private invite links are unsupported.
- Attributes such as created_at, is_forum, is_restricted, and admin_bots may be absent from certain responses.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/telegram/group.json`](../../../catalog/models/telegram/group.json) · Store page: https://www.sandbase.ai/model/telegram/group
