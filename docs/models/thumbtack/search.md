# Thumbtack Pro Search API: pricing, parameters and code examples

`thumbtack/search` · data API · Thumbtack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/thumbtack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=thumbtack%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search for local service professionals and businesses on Thumbtack by service keyword and ZIP Code. Returns matching vendor listings with hire metrics, ratings, review snippets, and response times.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=thumbtack%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=thumbtack%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thumbtack/search", "q": "house cleaning", "zip_code": "10001"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('thumbtack/search', {'q': 'house cleaning', 'zip_code': '10001'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("thumbtack/search", {
  "q": "house cleaning",
  "zip_code": "10001"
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
	result, err := c.Run(ctx, "thumbtack/search", sandbase.Params{
		"q": "house cleaning",
		"zip_code": "10001",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/thumbtack/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the service or project to find pros for. You can use anything that you would use in a regular Thumbtack search (e.g., house cleaning, plumber, or my kitchen sink is leaking). **Like Thumbtack's Find a…  |
| `zip_code` | string | yes | Parameter defines the US ZIP Code where the project is (e.g., 10001). Thumbtack shows the pros who serve this area.  |

## Details

This endpoint returns vendor listings from Thumbtack based on a project query and a geographic area. Users provide a search phrase and a standard US ZIP Code to retrieve relevant professionals serving that location. Each result includes provider identity details, customer ratings, response speed, and featured feedback.

### Use cases

- Compare response speeds and hire volumes across local service providers.
- Monitor competitor ratings and customer review highlights within specific postal codes.
- Aggregate qualified local contractor candidates for home maintenance and repairs.
- Evaluate market coverage and pricing badges for home service categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/thumbtack/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "house cleaning", "zip_code": "10001"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the service or project to find pros for. You can use anything that you would use in a regular Thumbtack search (e.g., house cleaning, plumber, or my kitchen sink is leaking). **Like Thumbtack's Find a pro button, the search is for the first service Thumbtack's search bar suggests for the query (e.g., Sink or Faucet Repair for my kitchen sink is leaking), shown in search_information.query_displayed.** |
| `zip_code` | string | Yes | Parameter defines the US ZIP Code where the project is (e.g., 10001). Thumbtack shows the pros who serve this area. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic_results": [
    {
      "badge": "Top Pro",
      "category_id": "219264413294461288",
      "highlights": [
        "103 hires on Thumbtack"
      ],
      "hires": 103,
      "link": "https://www.thumbtack.com/ny/new-york/house-cleaning/cleaning-chief/service/539925233317175305",
      "rating": 4.8,
      "rating_text": "Great",
      "response_time": "Responds in about 1 min",
      "review": {
        "snippet": "I was so impressed that he even brought his own house slippers and took off his shoes without me asking!",
        "snippet_highlighted_words": [
          "house"
        ],
        "text": "I was so impressed that he even brought his own house slippers and took off his shoes without me asking! \n\nLeo worked magic on my couch, which had stubborn s...",
        "user": "Jenelle A."
      },
      "reviews": 170,
      "serpapi_link": "https://serpapi.com/search.json?category_id=219264413294461288&engine=thumbtack_profile&service_id=539925233317175305&zip_code=10001",
      "service_id": "539925233317175305",
      "tags": [
        "Great value"
      ],
      "thumbnail": "https://production-next-images-cdn.thumbtack.com/i/526583348118102018/desktop/standard/400square-legacy",
      "title": "Cleaning Chief"
    }
  ],
  "search_information": {
    "query_displayed": "House Cleaning"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:35:06 UTC",
    "id": "6b315a5a66900e78231a7c33",
    "json_endpoint": "https://serpapi.com/searches/VH19sOXbPiuuVIyBYp5QS3DNGnYWx8Jp2zSc0A1Waw4/6b315a5a66900e78231a7c33.json",
    "markdown_endpoint": "https://serpapi.com/searches/VH19sOXbPiuuVIyBYp5QS3DNGnYWx8Jp2zSc0A1Waw4/6b315a5a66900e78231a7c33.md",
    "prettify_html_file": "https://serpapi.com/searches/VH19sOXbPiuuVIyBYp5QS3DNGnYWx8Jp2zSc0A1Waw4/6b315a5a66900e78231a7c33.prettify",
    "processed_at": "2026-12-27 18:35:06 UTC",
    "raw_html_file": "https://serpapi.com/searches/VH19sOXbPiuuVIyBYp5QS3DNGnYWx8Jp2zSc0A1Waw4/6b315a5a66900e78231a7c33.html",
    "status": "Success",
    "thumbtack_url": "https://www.thumbtack.com/instant-results/?keyword_pk=102906936611670860&zip_code=10001",
    "total_time_taken": 0.97
  },
  "search_parameters": {
    "engine": "thumbtack",
    "q": "house cleaning",
    "zip_code": "10001"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | The business or professional name of the service provider. |
| `organic_results[].service_id` | The unique identifier assigned to the specific service profile on Thumbtack. |
| `organic_results[].hires` | The total number of confirmed jobs the provider has completed on the platform. |
| `organic_results[].rating` | The average review score of the provider on a five-point scale. |
| `organic_results[].response_time` | The average time it takes for the professional to reply to customer inquiries. |
| `organic_results[].badge` | Platform status badge awarded to the provider, such as Top Pro. |
| `organic_results[].review.snippet` | A short excerpt from a recent customer review. |
| `search_information.query_displayed` | The standardized category or search term resolved by Thumbtack from the input query. |

### Notes

- Requires a valid 5-digit US ZIP Code in the zip_code parameter.
- The search uses the primary service category resolved by Thumbtack from the query string.
- Results contain an organic_results array with individual service provider profiles and performance metrics.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/thumbtack/search.json`](../../../catalog/models/thumbtack/search.json) · Store page: https://www.sandbase.ai/model/thumbtack/search
