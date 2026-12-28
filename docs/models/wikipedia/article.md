# Wikipedia Article Details API: pricing, parameters and code examples

`wikipedia/article` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Farticle#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Look up full content, metadata, sections, categories, and references for a Wikipedia article using its page link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Farticle#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Farticle#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/article", "url": "https://en.wikipedia.org/wiki/Mount_Everest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/article', {'url': 'https://en.wikipedia.org/wiki/Mount_Everest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/article", {
  "url": "https://en.wikipedia.org/wiki/Mount_Everest"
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
	result, err := c.Run(ctx, "wikipedia/article", sandbase.Params{
		"url": "https://en.wikipedia.org/wiki/Mount_Everest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/article` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Mount_Everest. Mobile links (en.m.wikipedia.org) and redirect links also work.  |

## Details

This endpoint returns detailed content and structured metadata for a specific Wikipedia entry based on its web address. It extracts the article title, plain text body, table of contents, external links, references, and related image assets. The request requires a standard, mobile, or redirect Wikipedia link in any language.

### Use cases

- Extract article plain text and section outlines for text analysis and natural language processing.
- Retrieve citations and reference links to cross-examine factual claims across web sources.
- Collect categories and external links to assist in building knowledge graph relations.
- Display article summaries, section headers, and image assets inside custom research readers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Mount_Everest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Mount_Everest. Mobile links (en.m.wikipedia.org) and redirect links also work. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article",
  "platform": "wikipedia",
  "results": {
    "categories": [
      "China–Nepal border"
    ],
    "external_links": [
      {
        "title": "27°59′18″N 86°55′31″E / 27.98833°N 86.92528°E / 27.98833; 86.92528",
        "url": "https://geohack.toolforge.org/geohack.php?pagename=Mount_Everest&params=27_59_18_N_86_55_31_E_type:mountain_scale:100000"
      }
    ],
    "id": "42179",
    "images": [
      "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/15/Mt._Everest_from_Gokyo_Ri_November_5%2C_2012.jpg/330px-Mt._Everest_from_Gokyo_Ri_November_5%2C_2012...."
    ],
    "language": "en",
    "platform": "wikipedia",
    "references": [
      {
        "text": "From Gokyo Ri",
        "urls": [
          "https://en.wikipedia.org/wiki/Gokyo_Ri"
        ]
      }
    ],
    "table_of_contents": [
      "1 Name"
    ],
    "text": "Earth's highest mountain\nNot to be confused with Mount Everett.\nSeveral terms redirect here. For other uses, see Everest (disambiguation), Sagarmatha (disamb...",
    "title": "Mount Everest",
    "url": "https://en.wikipedia.org/wiki/Mount_Everest"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric page identifier assigned by Wikipedia. |
| `results.title` | Main headline title of the Wikipedia article. |
| `results.language` | Language code representing the Wikipedia edition of the page. |
| `results.text` | Extracted plain text body content of the article. |
| `results.categories[]` | Category tag assigned to the article. |
| `results.table_of_contents[]` | Section header string from the article outline. |
| `results.images[]` | Direct URL pointing to an image asset displayed on the page. |
| `results.external_links[].url` | Destination web address of an external link found on the page. |
| `results.references[].text` | Text excerpt or citation description for a listed reference. |

### Notes

- Accepts standard desktop links, mobile links (such as en.m.wikipedia.org), and redirect URLs.
- Articles from any language edition of Wikipedia are supported.
- The references array includes citations that may or may not contain structured destination URLs depending on the page formatting.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/article.json`](../../../catalog/models/wikipedia/article.json) · Store page: https://www.sandbase.ai/model/wikipedia/article
