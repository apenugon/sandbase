# XING Company Directory Listings API: pricing, parameters and code examples

`xing/company-directory` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fcompany-directory#inspect)

**Price:** from $0.017084 per run, depending on parameters · **Modes:** sync

List curated company directory entries or industries from XING based on the chosen section.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/company-directory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/company-directory', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xing/company-directory", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xing/company-directory", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/xing/company-directory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `section` | string |  | Which part: top (default), industries, most_visited or city_top.  |

## Details

This endpoint returns entries from the XING company directory, including top companies, most visited profiles, regional selections, or industry totals. Users select a directory section and can optionally cap the number of returned records.

### Use cases

- Discover prominent XING company slugs for downstream profile lookups.
- Track ranked enterprise profiles across top and most visited directory categories.
- Retrieve industry categories alongside total company counts.
- Gather directory rankings and official profile links for competitive benchmarking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/company-directory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `section` | string | No | Which part: top (default), industries, most_visited or city_top. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_directory",
  "count": 10,
  "platform": "xing",
  "results": [
    {
      "id": "78992.5658d7",
      "logo_url": "https://www.xing.com/imagecache/public/scaled_original_image/eyJ1dWlkIjoiZTQ3ODJkYzUtYmI3ZS00YTk4LWJhZTItZTdjMmE3OGQ4YmY0IiwiYXBwX2NvbnRleHQiOiJlbnRpdHktcGFn...",
      "name": "HAMBURG WASSER",
      "platform": "xing",
      "rank": 1,
      "section": "top",
      "slug": "hamburgwasser",
      "url": "https://www.xing.com/pages/hamburgwasser"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The internal directory action name executed for the request. |
| `count` | The number of items returned in the results array. |
| `platform` | The source platform identifier. |
| `results[].id` | The unique identifier of the company directory entry. |
| `results[].name` | The official name of the company. |
| `results[].rank` | The ranking position of the company within the specified directory section. |
| `results[].section` | The directory section corresponding to this record. |
| `results[].slug` | The unique URL handle for the company page on XING. |
| `results[].url` | The public web address of the company profile. |
| `results[].logo_url` | The public image link to the company profile logo. |

### Notes

- Supported sections are top (default), industries, most_visited, and city_top.
- The limit parameter must be an integer of 1 or greater and only trims the available response without fetching additional pages.
- Results from the city_top section do not contain slug or url values.

### Pricing

$0.017084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/company-directory.json`](../../../catalog/models/xing/company-directory.json) · Store page: https://www.sandbase.ai/model/xing/company-directory
