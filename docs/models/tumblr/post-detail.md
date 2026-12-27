# Tumblr Post Details API: pricing, parameters and code examples

`tumblr/post-detail` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fpost-detail#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Get detailed content and engagement metrics for a single Tumblr post using its URL or identifier. Returns the full text, media links, tags, and interaction counts.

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
  -d '{"model": "tumblr/post-detail", "url": "https://www.tumblr.com/nasa/835375445258141696"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/post-detail', {'url': 'https://www.tumblr.com/nasa/835375445258141696'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tumblr/post-detail", {
  "url": "https://www.tumblr.com/nasa/835375445258141696"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tumblr/post-detail", sandbase.Params{
	"url": "https://www.tumblr.com/nasa/835375445258141696",
})
```

Same call via the path form: `POST /v1/api/tumblr/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain.  |

## Details

This endpoint retrieves data for an individual Tumblr post. It requires a post URL or a blog name paired with a post ID. The result includes the post text, media links, tags, and note statistics.

### Use cases

- Archive text and media assets from specific posts for research.
- Monitor post engagement metrics such as likes and reblogs over time.
- Extract tags from posts to classify content across external databases.
- Inspect reply counts and interaction volume on high-traffic posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tumblr.com/nasa/835375445258141696"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain. |

### Notes

- Accepts standard post links such as https://www.tumblr.com/nasa/835375445258141696.
- Accepts blog and post ID combinations such as nasa/835375445258141696, which is required for blogs hosted on custom domains.
- The note_count metric reflects the sum of all likes, reblogs, and replies.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/post-detail.json`](../../../catalog/models/tumblr/post-detail.json) · Store page: https://www.sandbase.ai/model/tumblr/post-detail
