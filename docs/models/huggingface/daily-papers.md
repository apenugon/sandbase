# Hugging Face Daily Papers API: pricing, parameters and code examples

`huggingface/daily-papers` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hugging-face.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=huggingface%2Fdaily-papers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List ranked daily academic papers from Hugging Face for a specified date or the latest issue.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fdaily-papers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fdaily-papers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/daily-papers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/daily-papers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("huggingface/daily-papers", {});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "huggingface/daily-papers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/huggingface/daily-papers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Optional: the Daily Papers day, YYYY-MM-DD; the latest issue when left out.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns a ranked list of featured research papers from Hugging Face Daily Papers, including titles, abstracts, arXiv IDs, and community engagement metrics. It accepts an optional calendar date and an optional item limit. When no date is provided, it outputs the most recent available daily collection.

### Use cases

- Track emerging machine learning research trends on a day-to-day basis.
- Aggregate community upvote and comment metrics for recent arXiv releases.
- Build automated notification digests for top-ranked daily AI papers.
- Archive historical daily rankings to analyze topic popularity over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/daily-papers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Optional: the Daily Papers day, YYYY-MM-DD; the latest issue when left out. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "daily_papers",
  "count": 20,
  "platform": "huggingface",
  "results": [
    {
      "arxiv_url": "https://arxiv.org/abs/2612.41052",
      "authors": [
        "Lngel Kyo"
      ],
      "collected_at": "2026-12-27T14:52:30+00:00",
      "comment_count": 2,
      "id": "2612.41052",
      "like_count": 0,
      "platform": "huggingface",
      "posted_at": "2026-12-23T19:00:00+00:00",
      "rank": 1,
      "summary": "GPU-parallel controllers for contact-rich manipulation face three coupled failure modes. Planners exploit deterministic 4-bit quantization staircases to hall...",
      "thumbnail_url": "https://cdn-thumbnails.huggingface.co/social-thumbnails/papers/2612.41052.png",
      "title": "PhysBarrier-WM: Division-Free Polytope Control Barriers, Stateless Antithetic Dithering, and Structure-Preserving Online World Models",
      "url": "https://huggingface.co/papers/2612.41052"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of paper entries returned in the response. |
| `results[].id` | The arXiv identifier for the paper. |
| `results[].title` | The full title of the paper. |
| `results[].summary` | The abstract or short text summary of the paper. |
| `results[].rank` | The numerical position of the paper in that day's featured ranking. |
| `results[].like_count` | The total number of upvotes the paper received on Hugging Face. |
| `results[].comment_count` | The number of user comments posted on the paper entry. |
| `results[].url` | The web link to the paper's discussion page on Hugging Face. |
| `results[].arxiv_url` | The direct web link to the paper's abstract page on arXiv. |
| `results[].authors[]` | The names of individual authors credited on the paper. |

### Notes

- Input dates must follow the YYYY-MM-DD format; omitting the date returns the latest issue.
- A single query returns up to 20 papers and does not support pagination.
- The limit parameter caps the returned array length and does not retrieve additional records beyond the daily set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/daily-papers.json`](../../../catalog/models/huggingface/daily-papers.json) · Store page: https://www.sandbase.ai/model/huggingface/daily-papers
