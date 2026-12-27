# Mastodon Public Timeline API: pricing, parameters and code examples

`mastodon/timeline` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ftimeline#inspect)

**Price:** from $0.002084 to $0.01042 per run, depending on parameters · **Modes:** sync

List recent public posts from a specified Mastodon instance timeline. Accepts an instance domain, a result limit, and pagination tokens.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/timeline"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/timeline', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mastodon/timeline", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mastodon/timeline", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/mastodon/timeline` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `instance` | string |  | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns public status posts appearing on a Mastodon instance timeline, along with author details, interaction statistics, and attached media. Callers can specify an instance domain or use the default server. Pagination is handled via cursor tokens to browse through older posts.

### Use cases

- Monitor trending hashtags and community discussions across different federated servers.
- Collect text content and interaction metrics from public feeds for sentiment analysis.
- Aggregate external announcements and status updates from open-source community servers.
- Archive public posts and media URLs for academic or social media research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/timeline" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep the two values consistent. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "timeline",
  "count": 20,
  "next_page_token": "pt1.v0cOD9jo2VBIPoXzzvD_Qmowi3FcYOCh6epQfbkB15G2Okw9bmnAwVue17FHj6VPFq80qecA9-RICBh7NVDOCSUikf3Pbly_Mauu128nFKqBNmX_ozEs1iBDyNPVVA6BlukRtvXeC0TXIWCN2jwxCC6xw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "author_name": "Christian",
      "author_username": "cschabetsberger",
      "comment_count": 0,
      "hashtags": [
        "40c3"
      ],
      "id": "117857470501676086",
      "instance": "mstdn.social",
      "language": "de",
      "like_count": 0,
      "platform": "mastodon",
      "posted_at": "2026-12-27T09:04:41+00:00",
      "reblog_count": 0,
      "text": "Good morning Hamburg!\n\nI‘m here, you are here, let‘s be model citizens and create some chaos!\n\n#40c3",
      "url": "https://mstdn.social/@cschabetsberger/117857470501676086"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the timeline post. |
| `results[].author_username` | The username handle of the post author. |
| `results[].author_name` | The display name of the post author. |
| `results[].text` | The text content of the status post. |
| `results[].instance` | The home instance domain of the author account. |
| `results[].posted_at` | The ISO 8601 timestamp recording when the post appeared. |
| `results[].reblog_count` | The number of times the post has been boosted or reblogged. |
| `results[].hashtags[]` | A hashtag tag extracted from the post body. |
| `next_page_token` | The token required to retrieve the subsequent page of timeline results. |

### Notes

- Provide the instance domain without protocol prefixes or paths (for example, fosstodon.org).
- The limit parameter controls the number of posts returned, accepting values between 1 and 100 with a default of 20.
- To fetch the next page, provide next_page_token into the page_token parameter while keeping other inputs unchanged.
- Page tokens remain valid for 24 hours, and the final page omits next_page_token.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/timeline.json`](../../../catalog/models/mastodon/timeline.json) · Store page: https://www.sandbase.ai/model/mastodon/timeline
