# Medium Topic Metrics API: pricing, parameters and code examples

`medium/tag-info` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Ftag-info#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Look up follower and post counts for a specific Medium topic using its tag slug or URL.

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
  -d '{"model": "medium/tag-info", "tag": "machine-learning"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/tag-info', {'tag': 'machine-learning'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("medium/tag-info", {
  "tag": "machine-learning"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "medium/tag-info", sandbase.Params{
	"tag": "machine-learning",
})
```

Same call via the path form: `POST /v1/api/medium/tag-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | A Medium topic such as machine-learning, or a medium.com/tag/ link. Only a-z, digits and hyphens; spaces become hyphens.  |

## Details

This endpoint returns audience and post volume metrics for a single Medium topic, including its title, follower count, and post count. It requires a topic tag slug containing letters, digits, and hyphens, or a direct Medium tag URL.

### Use cases

- Evaluate the audience reach of a Medium tag before selecting tags for an article.
- Track the growth of topic followers and total articles over time.
- Compare reader community sizes across competing or related subject tags.
- Identify high-volume subjects on Medium to guide editorial research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/tag-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "machine-learning"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | A Medium topic such as machine-learning, or a medium.com/tag/ link. Only a-z, digits and hyphens; spaces become hyphens. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag_info",
  "platform": "medium",
  "results": {
    "follower_count": 7378276,
    "platform": "medium",
    "post_count": 346109,
    "slug": "machine-learning",
    "title": "Machine Learning",
    "url": "https://medium.com/tag/machine-learning"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name executed for the request. |
| `platform` | The platform name for the response. |
| `results.follower_count` | Total number of users following the topic. |
| `results.platform` | The platform associated with the topic data. |
| `results.post_count` | Total number of posts associated with this topic. |
| `results.slug` | The URL-friendly identifier of the topic tag. |
| `results.title` | The display name of the topic. |
| `results.url` | The web address for the Medium topic tag page. |

### Notes

- Accepts either a raw tag slug such as 'machine-learning' or a full 'medium.com/tag/' web link.
- Slugs must consist only of lowercase letters, numbers, and hyphens, with spaces converted to hyphens.
- Returns data for one topic per request.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/tag-info.json`](../../../catalog/models/medium/tag-info.json) · Store page: https://www.sandbase.ai/model/medium/tag-info
