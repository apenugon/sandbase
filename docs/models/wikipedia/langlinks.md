# Wikipedia Language Editions API: pricing, parameters and code examples

`wikipedia/langlinks` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Flanglinks#inspect)

**Price:** $0.001062 per run in this example (actual price may vary) · **Modes:** sync

List all alternate language editions of a given Wikipedia article along with their localized titles, URLs, and language names.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001062 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001062)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Flanglinks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Flanglinks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/langlinks", "url": "https://en.wikipedia.org/wiki/Singapore"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/langlinks', {'url': 'https://en.wikipedia.org/wiki/Singapore'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/langlinks", {
  "url": "https://en.wikipedia.org/wiki/Singapore"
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
	result, err := c.Run(ctx, "wikipedia/langlinks", sandbase.Params{
		"url": "https://en.wikipedia.org/wiki/Singapore",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/langlinks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Singapore; the editions listed are all the others that have the article.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This API retrieves links to the same Wikipedia article across every other available language edition. It requires a full Wikipedia article URL in any language and accepts an optional limit to restrict the total number of returned entries. Each result includes the edition's language code, autonym, English name, localized title, and article link.

### Use cases

- Map equivalent Wikipedia articles across multiple languages for multilingual content research.
- Retrieve localized entity names and translations directly from corresponding Wikipedia titles.
- Build cross-language navigation links for encyclopedic and reference portals.
- Verify whether a topic exists in specific target language editions before translation workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/langlinks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Singapore"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Wikipedia article link in any language, such as https://en.wikipedia.org/wiki/Singapore; the editions listed are all the others that have the article. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "langlinks",
  "count": 100,
  "platform": "wikipedia",
  "results": [
    {
      "autonym": "аԥсшәа",
      "collected_at": "2026-12-27T15:00:15+00:00",
      "language": "ab",
      "language_name": "Abkhazian",
      "platform": "wikipedia",
      "rank": 1,
      "title": "Сингапур",
      "url": "https://ab.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D0%B3%D0%B0%D0%BF%D1%83%D1%80"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of language editions returned in the response. |
| `results[].language` | Language code for the target Wikipedia edition. |
| `results[].language_name` | Name of the language expressed in English. |
| `results[].autonym` | Native name of the language written in its own script. |
| `results[].title` | Title of the article in the target language edition. |
| `results[].url` | Full web link to the article on the target language Wikipedia site. |
| `results[].rank` | Ordinal position of the language entry in the results list. |
| `results[].collected_at` | Timestamp indicating when the data was retrieved. |

### Notes

- The url parameter accepts an article link from any language edition of Wikipedia.
- The limit parameter must be an integer of at least 1 and truncates the result array without fetching additional records.
- Articles with no corresponding entries in other languages return an empty results array with a count of 0.

### Pricing

$0.001062 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/langlinks.json`](../../../catalog/models/wikipedia/langlinks.json) · Store page: https://www.sandbase.ai/model/wikipedia/langlinks
