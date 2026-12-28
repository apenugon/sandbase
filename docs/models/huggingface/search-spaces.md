# Hugging Face Spaces Search API: pricing, parameters and code examples

`huggingface/search-spaces` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hugging-face.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=huggingface%2Fsearch-spaces#inspect)

**Price:** $0.010791 per run in this example (actual price may vary) · **Modes:** sync

Search public Hugging Face Spaces by keyword or author handle. Returns hosted application details including running app URLs, like counts, SDK environments, and tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fsearch-spaces#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fsearch-spaces#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/search-spaces"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/search-spaces', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("huggingface/search-spaces", {});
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
	result, err := c.Run(ctx, "huggingface/search-spaces", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/huggingface/search-spaces` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Optional order: likes (the default), trending or changed.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `author` | string |  | Optional: only what this user or organization published, such as openai or deepseek-ai.  |
| `keyword` | string |  | Optional search words, such as deepseek, qwen or code.  |

## Details

Retrieve ranked lists of public Hugging Face Spaces based on keywords, author names, or ranking criteria. The endpoint accepts filters for user accounts, search queries, and sorting orders such as trending status or likes. Each result provides links to the running application, repository locations, and runtime specifications.

### Use cases

- Track trending machine learning demonstrations across the Hugging Face ecosystem.
- Monitor public demonstrations hosted under a specific organization or user account.
- Discover hosted interfaces built with frameworks like Docker, Gradio, or Streamlit.
- Benchmark user engagement by filtering applications based on cumulative like counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/search-spaces" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author` | string | No | Optional: only what this user or organization published, such as openai or deepseek-ai. |
| `keyword` | string | No | Optional search words, such as deepseek, qwen or code. |
| `sort` | string | No | Optional order: likes (the default), trending or changed. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_spaces",
  "count": 20,
  "platform": "huggingface",
  "results": [
    {
      "app_url": "https://enzostvs-deepsite.hf.space",
      "author_username": "enzostvs",
      "collected_at": "2026-12-27T14:52:32+00:00",
      "created_at": "2025-03-26T19:26:05+00:00",
      "id": "enzostvs/deepsite",
      "like_count": 16546,
      "platform": "huggingface",
      "rank": 1,
      "sdk": "docker",
      "tags": [
        "docker"
      ],
      "title": "DeepSite v4",
      "updated_at": "2026-02-06T12:47:43+00:00",
      "url": "https://huggingface.co/spaces/enzostvs/deepsite"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Identifier string combining the author username and space name. |
| `results[].title` | Display title of the hosted application. |
| `results[].url` | Web address of the space repository on Hugging Face. |
| `results[].app_url` | Direct link to the running web application interface. |
| `results[].author_username` | Account name of the user or organization hosting the space. |
| `results[].like_count` | Total count of user likes received by the space. |
| `results[].sdk` | Runtime framework used by the application, such as Docker, Gradio, or Streamlit. |
| `results[].tags[]` | Category tag or environment flag assigned to the space. |
| `results[].rank` | Position of the entry in the returned search order, starting from 1. |
| `results[].created_at` | Timestamp showing when the space was first registered. |

### Notes

- Returns up to 20 results in a single response with no pagination options.
- Available sort values are likes, trending, and changed.
- The limit parameter accepts positive integers to restrict the count returned.

### Pricing

$0.010791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/search-spaces.json`](../../../catalog/models/huggingface/search-spaces.json) · Store page: https://www.sandbase.ai/model/huggingface/search-spaces
