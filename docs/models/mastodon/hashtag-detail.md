# Mastodon Hashtag Seven-Day Usage API: pricing, parameters and code examples

`mastodon/hashtag-detail` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fhashtag-detail#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Look up seven-day post volumes and distinct account totals for a specified hashtag on a Mastodon server. Returns overall activity along with day-by-day usage counts.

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
  -d '{"model": "mastodon/hashtag-detail", "hashtag": "caturday"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/hashtag-detail', {'hashtag': 'caturday'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mastodon/hashtag-detail", {
  "hashtag": "caturday"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mastodon/hashtag-detail", sandbase.Params{
	"hashtag": "caturday",
})
```

Same call via the path form: `POST /v1/api/mastodon/hashtag-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `hashtag` | string | yes | One hashtag, such as caturday, with or without the leading #.  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. The counts cover the posts that server can see.  |

## Details

This endpoint returns seven-day activity metrics for a specific hashtag across a Mastodon instance. It details the total post frequency, distinct account participation, and a day-by-day activity breakdown. Requests require a hashtag name and accept an optional server domain.

### Use cases

- Track daily volume spikes to detect trending topics on an instance.
- Measure community participation for recurring weekly hashtag events.
- Compare hashtag adoption and visibility across different Mastodon servers.
- Feed daily hashtag frequency metrics into social listening dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/hashtag-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hashtag": "caturday"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `hashtag` | string | Yes | One hashtag, such as caturday, with or without the leading #. |
| `instance` | string | No | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. The counts cover the posts that server can see. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hashtag_detail",
  "platform": "mastodon",
  "results": {
    "account_count": 633,
    "daily_usage": [
      {
        "accounts": 56,
        "day": "2026-12-27T00:00:00+00:00",
        "uses": 58
      }
    ],
    "id": "1362",
    "instance": "mastodon.social",
    "name": "Caturday",
    "platform": "mastodon",
    "url": "https://mastodon.social/tags/caturday",
    "use_count": 726
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The formatted name of the queried hashtag. |
| `results.instance` | The domain of the Mastodon server where the metrics were recorded. |
| `results.use_count` | The total number of times the hashtag appeared in posts over the last seven days. |
| `results.account_count` | The total number of unique accounts that included the hashtag over the last seven days. |
| `results.daily_usage[].day` | The date and timestamp representing the start of the 24-hour recording period. |
| `results.daily_usage[].uses` | The number of times the hashtag appeared in posts during that day. |
| `results.daily_usage[].accounts` | The number of unique accounts that included the hashtag during that day. |
| `results.url` | The web URL for the hashtag page on the target instance. |

### Notes

- The hashtag parameter accepts strings with or without a leading hash character.
- If no instance parameter is provided, the query defaults to mastodon.social.
- Metrics reflect only the posts and activity visible to the queried instance over a rolling seven-day window.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/hashtag-detail.json`](../../../catalog/models/mastodon/hashtag-detail.json) · Store page: https://www.sandbase.ai/model/mastodon/hashtag-detail
