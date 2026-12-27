# PTT Board Directory API: pricing, parameters and code examples

`ptt/board-categories` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fboard-categories#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List one level of PTT's board directory hierarchy, starting at the root level or inside a specified folder. Input an optional folder identifier to explore subcategories and individual boards.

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
  -d '{"model": "ptt/board-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/board-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ptt/board-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ptt/board-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ptt/board-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `class_id` | string |  | A folder number, the id of a row whose node_type is group. Leave it out to start at the top.  |

## Details

This endpoint returns the boards and category groups located inside a given folder of the PTT hierarchy. Supplying a folder identifier returns the items inside that folder, while omitting it retrieves the root directory. Each returned item indicates whether it is a navigable subfolder group or a terminal discussion board.

### Use cases

- Browse the PTT directory tree step-by-step from the top level down to specific boards.
- Discover board names and folder identifiers across university or regional categories.
- Map category structures to organize and index discussion forums.
- Determine whether a directory entry leads to another group folder or directly to a discussion board.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/board-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `class_id` | string | No | A folder number, the id of a row whose node_type is group. Leave it out to start at the top. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_categories",
  "count": 12,
  "platform": "ptt",
  "results": [
    {
      "category_name": "一一",
      "id": "2870",
      "name": "A_Group",
      "node_type": "group",
      "parent_id": "1",
      "platform": "ptt",
      "rank": 1,
      "title": "Σ市民廣場     報告站長 PTT咬我",
      "url": "https://www.ptt.cc/cls/2870"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of directory entries returned in the response. |
| `results[].id` | The identifier of the item, which serves as a folder number for groups or a board name for boards. |
| `results[].name` | The internal system name of the group or board. |
| `results[].node_type` | The entry type, returning group for a folder or board for a discussion forum. |
| `results[].parent_id` | The identifier of the parent folder containing this entry. |
| `results[].rank` | The numeric sorting order of the entry within its current folder. |
| `results[].title` | The descriptive title and display label of the group or board. |
| `results[].url` | The web address linking to the board or category listing on PTT. |

### Notes

- Omit class_id to retrieve the top-level root directory.
- Pass the id of an entry with node_type set to group into class_id to inspect that subfolder.
- Setting limit caps the maximum number of items returned in the response.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/board-categories.json`](../../../catalog/models/ptt/board-categories.json) · Store page: https://www.sandbase.ai/model/ptt/board-categories
