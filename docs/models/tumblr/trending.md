# Tumblr Trending Posts API: pricing, parameters and code examples

`tumblr/trending` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Ftrending#inspect)

**Price:** from $0.010062 per run, depending on parameters · **Modes:** sync

Get posts currently trending on Tumblr's Explore page with their like, reblog, and reply totals. Accepts an optional limit parameter to restrict the number of results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010062 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010062)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tumblr/trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tumblr/trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tumblr/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the top 20 trending posts featured on Tumblr's Explore page, including engagement metrics like likes, reblogs, and replies. No request parameters are required to fetch the standard set of posts. An optional limit integer can be supplied to cap the response size.

### Use cases

- Monitor viral media and emerging meme formats across Tumblr in real time.
- Track engagement benchmarks for top-performing content by comparing like and reblog counts.
- Feed trending Tumblr discussions into an external social intelligence dashboard.
- Identify influential blogs and creators currently gaining visibility on the Explore tab.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- Returns at most 20 trending posts in a single call.
- The limit parameter must be an integer greater than or equal to 1, which trims the result count without fetching extra items.
- Omitting all parameters returns the full standard batch of trending posts.

### Pricing

$0.010062 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/trending.json`](../../../catalog/models/tumblr/trending.json) · Store page: https://www.sandbase.ai/model/tumblr/trending
