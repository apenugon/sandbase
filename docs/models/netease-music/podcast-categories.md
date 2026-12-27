# NetEase Cloud Music Podcast Categories API: pricing, parameters and code examples

`netease-music/podcast-categories` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fpodcast-categories#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List podcast categories available on NetEase Cloud Music along with category identifiers, display names, and icon URLs. Accepts an optional limit parameter to cap the number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/podcast-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/podcast-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("netease-music/podcast-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "netease-music/podcast-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/netease-music/podcast-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves the official list of podcast categories from NetEase Cloud Music, including their unique IDs, Chinese names, ranks, and associated category icon links. No parameters are required to fetch the full catalog. An optional limit parameter can be supplied to restrict the number of returned items.

### Use cases

- Building navigation menus and taxonomy filters for podcast discovery interfaces.
- Mapping NetEase Cloud Music category IDs to external audio tagging systems.
- Displaying category cards with official icons and localized labels in audio apps.
- Tracking additions or structural changes to NetEase podcast genre classifications over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/podcast-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "podcast_categories",
  "count": 19,
  "platform": "netease_music",
  "results": [
    {
      "collected_at": "2026-12-27T09:05:32+00:00",
      "icon_url": "https://p3.music.126.net/icULXvfqWJMFvcjTrXSLeA==/109951165406422565.jpg",
      "id": "3",
      "name": "情感",
      "platform": "netease_music",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed API action. |
| `count` | Total number of category records returned in the response. |
| `platform` | Identifier of the source platform. |
| `results[].collected_at` | UTC timestamp recording when the category data was retrieved. |
| `results[].icon_url` | Direct URL pointing to the visual icon image for the category. |
| `results[].id` | Unique identifier for the podcast category. |
| `results[].name` | Display title of the podcast category in Chinese. |
| `results[].rank` | Numerical display position or sort rank of the category. |

### Notes

- No parameters are required to fetch the full set of podcast categories.
- The limit parameter accepts an integer of 1 or greater to restrict the number of results returned.
- The complete dataset typically contains around 19 standard categories.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/podcast-categories.json`](../../../catalog/models/netease-music/podcast-categories.json) · Store page: https://www.sandbase.ai/model/netease-music/podcast-categories
