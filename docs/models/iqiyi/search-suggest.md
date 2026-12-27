# iQIYI Search Suggestions API: pricing, parameters and code examples

`iqiyi/search-suggest` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fsearch-suggest#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

Search iQIYI for autocomplete suggestions and recommended video titles using a text query.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=20 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(20.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/search-suggest", "keyword": "狂飙"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/search-suggest', {'keyword': '狂飙'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("iqiyi/search-suggest", {
  "keyword": "狂飙"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "iqiyi/search-suggest", sandbase.Params{
	"keyword": "狂飙",
})
```

Same call via the path form: `POST /v1/api/iqiyi/search-suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. default `20`; range 1–20 |
| `keyword` | string | yes | What you would type in iQIYI's search box, up to 100 characters.  |

## Details

Retrieve search query suggestions and top-matching titles from iQIYI using a text keyword. The endpoint returns up to 20 suggestions with ranking and release year data. Closer title matches also provide album identifiers, content URLs, poster images, and cast details.

### Use cases

- Power autocomplete dropdowns in video discovery applications.
- Discover related search phrases and variations for popular Chinese dramas.
- Extract direct video URLs and poster artwork for top-ranking titles.
- Resolve partial user input to official iQIYI album IDs and categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/search-suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "狂飙"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | What you would type in iQIYI's search box, up to 100 characters. |
| `limit` | integer | No | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_suggest",
  "count": 20,
  "platform": "iqiyi",
  "results": [
    {
      "album_id": "5328486914190101",
      "cast_names": [
        "张译"
      ],
      "category": "电视剧",
      "category_id": "2",
      "directors": [
        "徐纪周"
      ],
      "image_url": "https://pic0.iqiyipic.com/image/20231113/8b/04/a_100476174_m_601_m44.jpg",
      "platform": "iqiyi",
      "rank": 1,
      "title": "狂飙",
      "url": "https://www.iqiyi.com/a_1fkgtbddd2x.html",
      "year": "2023"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of suggestions returned in the response. |
| `results[].rank` | Numerical position of the suggestion in the search list. |
| `results[].title` | Suggested search query or specific video title. |
| `results[].album_id` | Unique iQIYI identifier for the title, or 0 if no direct media album matches. |
| `results[].category` | Media category label, such as television drama. |
| `results[].url` | Web address for the title page on iQIYI. |
| `results[].image_url` | URL pointing to the poster image thumbnail. |
| `results[].cast_names[]` | Name of an actor featured in the matched title. |
| `results[].year` | Release year associated with the title or search query. |

### Notes

- The keyword parameter accepts query text up to 100 characters.
- The limit parameter accepts an integer between 1 and 20, defaulting to 20.
- Detailed metadata like url, image_url, cast_names, and category only appear on exact or close title matches; other suggestions return empty arrays or zero values.

### Pricing

$0.0045 per block of 20 rows: the default 20 rows cost $0.0045, up to 20 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/search-suggest.json`](../../../catalog/models/iqiyi/search-suggest.json) · Store page: https://www.sandbase.ai/model/iqiyi/search-suggest
