# Influencers.club Dictionary Yt Topics API: pricing, parameters and code examples

`influencers-club/dictionary-yt-topics` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-yt-topics#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Youtube Topics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-yt-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-yt-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-yt-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-yt-topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-yt-topics", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-yt-topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-yt-topics` with the body above minus `model`.

## Details

The Influencers.club Dictionary Yt Topics API returns a standard taxonomy of YouTube topic classifications and their associated sub-topics. It does not require any request parameters or body to retrieve the full list. Use this endpoint to look up valid YouTube categories for filtering and discovery workflows.

### Use cases

- Populate dropdown menus for YouTube creator search filters based on official topic categories.
- Map internal content categories to recognized YouTube topic and sub-topic taxonomies.
- Validate topic and sub-topic input values prior to querying creator search APIs.
- Group creators into high-level content verticals such as Gaming, Lifestyle, or Entertainment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-yt-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "filter": "youtube_topics",
    "sub_topic_details": [
      "Action game"
    ],
    "topic_details": "Gaming"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | An array of topic group objects containing primary categories and their nested sub-topics. |
| `[].topic_details` | The primary high-level YouTube topic name, such as Gaming, Lifestyle, or Entertainment. |
| `[].sub_topic_details` | A list of sub-topic names associated with the primary topic category. |
| `[].sub_topic_details[]` | A specific sub-topic string classification, such as Action game or Fitness. |

### Notes

- The request takes an empty JSON object `{}` and requires no parameters.
- Returns a static array of topic groups; if no data matches or is available, an empty array is returned.
- For related taxonomy lookups, see [influencers-club/dictionary-niche](/apis/influencers-club/dictionary-niche) and [influencers-club/dictionary-sub-niche](/apis/influencers-club/dictionary-sub-niche).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-yt-topics.json`](../../../catalog/models/influencers-club/dictionary-yt-topics.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-yt-topics
