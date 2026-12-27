# Tumblr Post Likes, Reblogs, and Replies API: pricing, parameters and code examples

`tumblr/post-notes` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fpost-notes#inspect)

**Price:** from $0.06 per run, depending on parameters · **Modes:** sync

List the most recent likes, reblogs, and replies for a specific Tumblr post using its URL or post identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/post-notes", "url": "https://nasa.tumblr.com/post/835375445258141696"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/post-notes', {'url': 'https://nasa.tumblr.com/post/835375445258141696'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tumblr/post-notes", {
  "url": "https://nasa.tumblr.com/post/835375445258141696"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tumblr/post-notes", sandbase.Params{
	"url": "https://nasa.tumblr.com/post/835375445258141696",
})
```

Same call via the path form: `POST /v1/api/tumblr/post-notes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves recent interaction notes and total engagement counts for a single Tumblr post. It accepts a standard post link or a blog and post identifier. A single call provides up to roughly 50 recent interactions without support for subsequent pages.

### Use cases

- Track recent user engagement on a specific post across likes, reblogs, and replies.
- Inspect aggregate interaction totals to measure overall post reach.
- Identify accounts actively interacting with a brand or topic.
- Distinguish between passive likes and active reblogs or comments for performance analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/post-notes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://nasa.tumblr.com/post/835375445258141696"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A post link such as https://www.tumblr.com/nasa/835375445258141696, or blog/post ID, such as nasa/835375445258141696. Use the second form for blogs on their own domain. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- Accepts either a standard Tumblr post link or a blog/post ID path, which is recommended for custom domain blogs.
- Returns up to approximately 50 recent notes per request without pagination.
- Setting a limit trims the returned items from the batch but does not load older records.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/post-notes.json`](../../../catalog/models/tumblr/post-notes.json) · Store page: https://www.sandbase.ai/model/tumblr/post-notes
