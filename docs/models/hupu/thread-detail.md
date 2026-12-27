# Hupu Thread Details API: pricing, parameters and code examples

`hupu/thread-detail` · data API · Hupu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hupu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hupu%2Fthread-detail#inspect)

**Price:** from $0.025001 per run, depending on parameters · **Modes:** sync

Get content, author information, and engagement statistics for a single Hupu forum thread using its URL or thread ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hupu/thread-detail", "url": "https://bbs.hupu.com/644373697.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hupu/thread-detail', {'url': 'https://bbs.hupu.com/644373697.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hupu/thread-detail", {
  "url": "https://bbs.hupu.com/644373697.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hupu/thread-detail", sandbase.Params{
	"url": "https://bbs.hupu.com/644373697.html",
})
```

Same call via the path form: `POST /v1/api/hupu/thread-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Hupu thread link such as https://bbs.hupu.com/644373697.html, or just the thread ID 644373697. Other forms are rejected before any charge.  |

## Details

This endpoint returns the primary post content, author metadata, and performance metrics for a specific Hupu discussion thread. It requires a full thread URL or a numeric thread ID. It provides the initial post body and does not include user replies.

### Use cases

- Track view counts, replies, and light votes to gauge audience interest on forum discussions.
- Monitor user sentiment and community topics within specific Hupu boards.
- Extract initial post text and author IP locations for demographic and regional discourse analysis.
- Archive forum discussion metadata and author profiles for research or compliance.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hupu/thread-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bbs.hupu.com/644373697.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Hupu thread link such as https://bbs.hupu.com/644373697.html, or just the thread ID 644373697. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "thread_detail",
  "platform": "hupu",
  "results": {
    "author_id": "100444964",
    "author_username": "金牌在腰骑马带刀",
    "board_name": "步行街主干道",
    "collected_at": "2026-12-27T08:40:34+00:00",
    "id": "644373697",
    "ip_location": "湖北",
    "light_count": 50,
    "platform": "hupu",
    "posted_at": "2026-12-02T12:16:18+00:00",
    "recommend_count": 469,
    "reply_count": 709,
    "text": "越南这是怎么了……",
    "title": "越南这是怎么了……",
    "url": "https://bbs.hupu.com/644373697.html",
    "view_count": 1021581
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the thread. |
| `results.title` | The headline of the thread. |
| `results.text` | The main plain text content of the thread post. |
| `results.author_username` | The username of the account that submitted the thread. |
| `results.author_id` | The unique numeric account identifier of the thread author. |
| `results.board_name` | The name of the forum section where the thread is located. |
| `results.ip_location` | The regional location of the author as displayed on Hupu. |
| `results.view_count` | The total number of views the thread has accumulated. |
| `results.reply_count` | The total number of replies on the thread. |
| `results.light_count` | The count of light votes awarded to the thread. |

### Notes

- Accepts either a full thread link such as https://bbs.hupu.com/644373697.html or simply the numeric thread ID.
- This endpoint returns only the main post data; comment lists must be fetched via the separate replies endpoint.
- Input strings that do not match the expected URL format or numeric ID are rejected.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hupu/thread-detail.json`](../../../catalog/models/hupu/thread-detail.json) · Store page: https://www.sandbase.ai/model/hupu/thread-detail
