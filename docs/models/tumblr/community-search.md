# Tumblr Community Search API: pricing, parameters and code examples

`tumblr/community-search` · data API · Tumblr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tumblr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tumblr%2Fcommunity-search#inspect)

**Price:** from $0.002521 per run, depending on parameters · **Modes:** sync

Search Tumblr communities by keyword and retrieve matching groups alongside their member counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002521 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002521)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tumblr/community-search", "keyword": "art"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tumblr/community-search', {'keyword': 'art'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tumblr/community-search", {
  "keyword": "art"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tumblr/community-search", sandbase.Params{
	"keyword": "art",
})
```

Same call via the path form: `POST /v1/api/tumblr/community-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | Words to find in communities, such as art, up to 100 characters.  |

## Details

This API returns Tumblr communities matching a specified keyword query, including details such as member counts. It requires a keyword string of up to 100 characters and accepts an optional limit parameter to cap result size. Each query returns up to approximately 10 community matches.

### Use cases

- Discover niche Tumblr communities around specific hobbies or fandoms.
- Track membership sizes across groups focused on designated topics.
- Identify active communities for social audience research.
- Monitor topic-based discussion groups across the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tumblr/community-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "art"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in communities, such as art, up to 100 characters. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- The keyword parameter accepts query strings up to 100 characters in length.
- Queries with no matching communities return an empty result list.
- A single query yields up to approximately 10 matching communities.
- Setting the limit parameter restricts the output count without altering retrieval behavior.

### Pricing

$0.002521 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tumblr/community-search.json`](../../../catalog/models/tumblr/community-search.json) · Store page: https://www.sandbase.ai/model/tumblr/community-search
