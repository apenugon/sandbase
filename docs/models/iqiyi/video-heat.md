# iQIYI Video and Album Heat Scores API: pricing, parameters and code examples

`iqiyi/video-heat` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fvideo-heat#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Look up iQIYI popularity heat scores for specified video and album identifiers.

## Pricing

- Depends on parameters (`params.targets`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.targets ?? []) * 1.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/video-heat", "targets": ["5585179985456401", "2832146796149801"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/video-heat', {'targets': ['5585179985456401', '2832146796149801']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("iqiyi/video-heat", {
  "targets": [
    "5585179985456401",
    "2832146796149801"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "iqiyi/video-heat", sandbase.Params{
	"targets": []any{"5585179985456401", "2832146796149801"},
})
```

Same call via the path form: `POST /v1/api/iqiyi/video-heat` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `targets` | array | yes | An array of 1 to 20 numeric album or video IDs, without repeats: the album_id or id on toplist, hot_lists or library rows.  |

## Details

Retrieve official iQIYI heat index scores for specific video or album IDs. The endpoint accepts an array of unique numeric IDs and returns the corresponding engagement score for each found title. Values represent iQIYI's platform heat metric rather than direct view counts.

### Use cases

- Compare audience engagement metrics across multiple iQIYI drama series.
- Track popularity changes for specific show episodes over time.
- Verify the trending status of newly released streaming titles.
- Populate internal media analytics dashboards with official platform heat indicators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/video-heat" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["5585179985456401", "2832146796149801"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `targets` | array<string> | Yes | An array of 1 to 20 numeric album or video IDs, without repeats: the album_id or id on toplist, hot_lists or library rows. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_heat",
  "count": 2,
  "platform": "iqiyi",
  "results": [
    {
      "heat_count": 7299,
      "id": "5585179985456401",
      "platform": "iqiyi"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of action executed for the query. |
| `count` | The total number of matching items returned in the response. |
| `platform` | The streaming platform name for the overall response. |
| `results` | A list of records containing heat scores for each found ID. |
| `results[].heat_count` | The numeric heat score assigned by iQIYI. |
| `results[].id` | The unique numeric video or album identifier. |
| `results[].platform` | The platform associated with the individual result item. |

### Notes

- The targets array accepts between 1 and 20 unique numeric album or video IDs.
- Identifiers that have no heat score recorded are omitted from the results array.
- The limit parameter restricts the maximum number of rows returned in the response.

### Pricing

$0.001 per item in `targets`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/video-heat.json`](../../../catalog/models/iqiyi/video-heat.json) · Store page: https://www.sandbase.ai/model/iqiyi/video-heat
