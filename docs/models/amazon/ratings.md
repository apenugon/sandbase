# Amazon Product Rating Summary API: pricing, parameters and code examples

`amazon/ratings` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fratings#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up product ratings, star distributions, and review feedback summaries for an Amazon product using its URL or ASIN.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fratings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fratings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/ratings", "url": "https://www.amazon.com/dp/B0CGCMS31N"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/ratings', {'url': 'https://www.amazon.com/dp/B0CGCMS31N'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/ratings", {
  "url": "https://www.amazon.com/dp/B0CGCMS31N"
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
	result, err := c.Run(ctx, "amazon/ratings", sandbase.Params{
		"url": "https://www.amazon.com/dp/B0CGCMS31N",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An Amazon product link on any of the 21 stores product_stock takes, such as https://www.amazon.com/dp/B0CGCMS31N, or a 10-character ASIN with the store in domain.  |
| `domain` | string |  | The store for a bare ASIN, written as in product_stock; amazon.com when left out. Supported sites: amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp, amazon.com.au, amazon.de, amazon.es,…  |

## Details

This endpoint retrieves average scores, total rating counts, and percentage breakdowns across star ratings for Amazon items. It also extracts AI review summaries and topic sentiments when available on the product page. Requests require an Amazon product URL or a 10-character ASIN with an optional store domain.

### Use cases

- Track star distribution trends across competing items in a product catalog.
- Extract customer feedback themes and topic sentiment scores for market research.
- Identify product quality issues by monitoring low-star rating percentages.
- Display review counts and average rating scores inside external inventory dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.amazon.com/dp/B0CGCMS31N"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An Amazon product link on any of the 21 stores product_stock takes, such as https://www.amazon.com/dp/B0CGCMS31N, or a 10-character ASIN with the store in domain. |
| `domain` | string | No | The store for a bare ASIN, written as in product_stock; amazon.com when left out. Supported sites: amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp, amazon.com.au, amazon.de, amazon.es, amazon.co.uk, amazon.fr, amazon.it, amazon.nl, amazon.ae, amazon.sg, amazon.se, amazon.pl, amazon.com.be, amazon.com.tr, amazon.sa, amazon.ie. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ratings",
  "platform": "amazon",
  "results": {
    "ai_summary": "Customers consider this phone case a great quality product that provides good protection, works well, and is reliable, and they love the color. Some find it ...",
    "asin": "B0CGCMS31N",
    "collected_at": "2026-12-27T14:47:00+00:00",
    "platform": "amazon",
    "rating": 4.5,
    "rating_count": 10830,
    "rating_distribution": {
      "1": 6,
      "2": 2,
      "3": 5,
      "4": 9,
      "5": 78
    },
    "rating_scale": 5,
    "review_topics": [
      "quality"
    ],
    "review_topics_detail": [
      {
        "keyword": "quality",
        "mention_count": 1051,
        "positive_count": 883,
        "sentiment": "positive",
        "summary": "Customers consider this a great phone case and love its quality."
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.rating` | Average product rating score on a scale from 0 to 5. |
| `results.rating_count` | Total count of customer ratings submitted for the product. |
| `results.rating_distribution` | Whole-percentage share of ratings assigned to each star level from 1 to 5. |
| `results.ai_summary` | Platform-generated text summary of customer reviews. |
| `results.review_topics[]` | Keyword or theme frequently cited across customer reviews. |
| `results.review_topics_detail[].keyword` | Specific topic name referenced in the review breakdown. |
| `results.review_topics_detail[].mention_count` | Number of times customers referenced the topic in reviews. |
| `results.review_topics_detail[].sentiment` | Overall sentiment classification assigned to the topic. |
| `results.review_topics_detail[].summary` | Text explanation describing customer consensus on the topic. |

### Notes

- Accepts either a full Amazon product URL or a 10-character ASIN.
- Defaults to amazon.com when using a bare ASIN and the domain field is omitted.
- AI summary and topic breakdown fields appear only when available on the source listing.
- Queries for nonexistent products return an empty result.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/ratings.json`](../../../catalog/models/amazon/ratings.json) · Store page: https://www.sandbase.ai/model/amazon/ratings
