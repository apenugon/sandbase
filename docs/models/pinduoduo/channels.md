# Pinduoduo Channel Sections API: pricing, parameters and code examples

`pinduoduo/channels` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fchannels#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List navigation sections and subsection hierarchies across Pinduoduo channels with an optional result limit.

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
  -d '{"model": "pinduoduo/channels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/channels', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pinduoduo/channels", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pinduoduo/channels", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pinduoduo/channels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves navigation sections and subsections across four Pinduoduo channels: subsidy, fashion, medical, and women's wear. It returns section identifiers, hierarchy levels, display names, and parent links in a single payload. The request accepts an optional limit parameter to cap the number of returned entries.

### Use cases

- Retrieve section identifiers required to query specific Pinduoduo channel feeds.
- Map parent-child hierarchies between main sections and subsections across promotional channels.
- Track new navigation tabs or localized label changes across supported channels over time.
- Populate internal catalog menus with localized Chinese navigation names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/channels" \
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
  "action": "channels",
  "count": 320,
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:42:51+00:00",
      "id": "TFRQ0v00000Y_149910",
      "level": 1,
      "name": "精选",
      "platform": "pinduoduo",
      "rank": 1,
      "section": "subsidy",
      "section_name": "百亿补贴"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of section items returned in the response. |
| `results[].id` | Unique section identifier used as the channel parameter for feed queries. |
| `results[].level` | Hierarchy depth of the entry, where 1 indicates a main section and 2 indicates a subsection. |
| `results[].name` | Display name of the section. |
| `results[].parent_id` | Identifier of the parent section for level 2 subsections. |
| `results[].rank` | Display position of the section within the channel listing. |
| `results[].section` | Channel identifier code, such as subsidy, fashion, medical, or women. |
| `results[].section_name` | Chinese display name of the channel containing the section. |

### Notes

- Omit all request parameters to retrieve all available channel sections without pagination.
- The limit parameter accepts positive integers (at least 1) to trim the total number of returned rows.
- Parent identifiers are present only on level 2 subsections to link them to their main section.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/channels.json`](../../../catalog/models/pinduoduo/channels.json) · Store page: https://www.sandbase.ai/model/pinduoduo/channels
