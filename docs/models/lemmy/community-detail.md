# Lemmy Community Details API: pricing, parameters and code examples

`lemmy/community-detail` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunity-detail#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Look up metadata, membership stats, and moderation rosters for a specific Lemmy community using its handle and server name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/community-detail", "community": "technology@lemmy.world"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/community-detail', {'community': 'technology@lemmy.world'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("lemmy/community-detail", {
  "community": "technology@lemmy.world"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "lemmy/community-detail", sandbase.Params{
	"community": "technology@lemmy.world",
})
```

Same call via the path form: `POST /v1/api/lemmy/community-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too.  |
| `community` | string | yes | Community name such as technology@lemmy.world; without the server part it is looked up on instance.  |

## Details

This endpoint returns Lemmy community details including descriptions, total posts, comment counts, and active user metrics. It accepts a community name along with an optional server instance domain. If no instance is specified, it checks the default instance.

### Use cases

- Track community growth by monitoring subscriber and active user numbers over time.
- Display community icons, banners, and descriptions inside custom fediverse clients.
- Audit moderation team rosters across federated communities.
- Evaluate community engagement by analyzing daily, weekly, and monthly active user counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/community-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community": "technology@lemmy.world"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `community` | string | Yes | Community name such as technology@lemmy.world; without the server part it is looked up on instance. |
| `instance` | string | No | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_detail",
  "platform": "lemmy",
  "results": {
    "active_users_day": "3156",
    "active_users_month": "15559",
    "active_users_week": "8479",
    "banner_url": "https://lemmy.world/pictrs/image/be818d42-f96f-4a33-b963-2a6e35938d54.png",
    "comment_count": 978667,
    "created_at": "2023-06-11T02:16:17+00:00",
    "description": "This is a [most excellent](https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExN3N0NmhuODNib3d3Nzg0OHU2bTFqMXAzNW42Y2JsOTVmenNsNG8ycSZlcD12MV9pbnRlcm5hbF9naWZfY...",
    "icon_url": "https://lemmy.world/pictrs/image/2a85bf08-5c07-4326-8dad-f549bfb2189e.png",
    "id": "1442",
    "instance": "lemmy.zip",
    "is_nsfw": false,
    "is_posting_restricted": false,
    "moderators": [
      {
        "display_name": "L3s",
        "id": "184016",
        "url": "https://lemmy.world/u/L3s",
        "username": "L3s"
      }
    ],
    "name": "technology",
    "origin_url": "https://lemmy.world/c/technology",
    "platform": "lemmy",
    "post_count": 22805,
    "subscriber_count": 92230,
    "title": "Technology",
    "updated_at": "2026-12-26T22:29:38+00:00",
    "url": "https://lemmy.world/c/technology"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Short unique identifier name of the community. |
| `results.title` | Display title of the community. |
| `results.description` | Markdown-formatted community summary and rules text. |
| `results.subscriber_count` | Total count of users subscribed to the community. |
| `results.post_count` | Total number of posts submitted to the community. |
| `results.comment_count` | Total number of comments within the community. |
| `results.active_users_day` | Number of unique active users recorded in the last 24 hours. |
| `results.is_nsfw` | Indicates whether the community is marked for mature audiences. |
| `results.moderators[].username` | Handle of a moderator assigned to the community. |

### Notes

- Pass the community parameter formatted as community@instance (for example, technology@lemmy.world) or pass the simple name if querying the default instance.
- The instance parameter defaults to lemmy.zip when not provided.
- Active user counts (active_users_day, active_users_week, active_users_month) are returned as strings.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/community-detail.json`](../../../catalog/models/lemmy/community-detail.json) · Store page: https://www.sandbase.ai/model/lemmy/community-detail
