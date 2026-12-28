# Grokipedia Article Details API: pricing, parameters and code examples

`grokipedia/article` · data API · Grokipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/grokipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=grokipedia%2Farticle#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve full text, table of contents, internal links, and external references for a Grokipedia page using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=grokipedia%2Farticle#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=grokipedia%2Farticle#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "grokipedia/article", "url": "https://grokipedia.com/page/Mount_Everest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('grokipedia/article', {'url': 'https://grokipedia.com/page/Mount_Everest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("grokipedia/article", {
  "url": "https://grokipedia.com/page/Mount_Everest"
});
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
	result, err := c.Run(ctx, "grokipedia/article", sandbase.Params{
		"url": "https://grokipedia.com/page/Mount_Everest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/grokipedia/article` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Grokipedia article link, such as https://grokipedia.com/page/Mount_Everest.  |

## Details

This endpoint extracts structured article content from Grokipedia. It requires a specific article URL as input. Output includes the title, full body text, section headings, cross-links, and citation sources.

### Use cases

- Extract article text and headers for automated research summarization pipelines.
- Collect reference citations and external sources linked across specific topic pages.
- Build topic graphs by mapping cross-linked Grokipedia articles.
- Monitor page contents and referenced facts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/grokipedia/article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://grokipedia.com/page/Mount_Everest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Grokipedia article link, such as https://grokipedia.com/page/Mount_Everest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article",
  "platform": "grokipedia",
  "results": {
    "id": "Mount_Everest",
    "links": [
      {
        "text": "Himalayas",
        "url": "https://grokipedia.com/page/Himalayas"
      }
    ],
    "platform": "grokipedia",
    "references": [
      {
        "title": "Mount Everest: China and Nepal agree on height after years of dispute",
        "url": "https://www.cnn.com/travel/article/mount-everest-height-intl-hnk-scli"
      }
    ],
    "table_of_contents": [
      "Naming and Etymology"
    ],
    "text": "Mount Everest is Earth's highest mountain above sea level, with an elevation of 8,848.86 meters (29,031.7 feet) as jointly measured by Nepal and China in 202...",
    "title": "Mount Everest",
    "url": "https://grokipedia.com/page/Mount_Everest"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique slug or identifier for the article. |
| `results.title` | Title of the Grokipedia article. |
| `results.text` | Full text content of the article. |
| `results.table_of_contents[]` | Section heading listed in the table of contents. |
| `results.links[].text` | Anchor text of an internal Grokipedia link. |
| `results.links[].url` | Target URL of an internal Grokipedia link. |
| `results.references[].title` | Title of an external reference citation. |
| `results.references[].url` | Web address of an external reference citation. |
| `results.url` | Canonical URL of the retrieved article. |

### Notes

- The `url` parameter requires a complete Grokipedia page URL including the protocol and domain.
- Internal page links and external citation sources are grouped into separate arrays in the response.
- Body text is returned as a single consolidated text string without HTML markup.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/grokipedia/article.json`](../../../catalog/models/grokipedia/article.json) · Store page: https://www.sandbase.ai/model/grokipedia/article
