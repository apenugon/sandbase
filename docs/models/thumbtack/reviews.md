# Thumbtack Pro Service Reviews API: pricing, parameters and code examples

`thumbtack/reviews` · data API · Thumbtack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/thumbtack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=thumbtack%2Freviews#inspect)

**Price:** $0.01 per call · **Modes:** sync

List customer reviews for a specific professional service on Thumbtack using its service ID. Filter and sort feedback by ratings, submission dates, search keywords, or specific project topics.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=thumbtack%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=thumbtack%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thumbtack/reviews", "service_id": "433261079401029632", "category_id": "13547107"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('thumbtack/reviews', {'service_id': '433261079401029632', 'category_id': '13547107'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("thumbtack/reviews", {
  "service_id": "433261079401029632",
  "category_id": "13547107"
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
	result, err := c.Run(ctx, "thumbtack/reviews", sandbase.Params{
		"service_id": "433261079401029632",
		"category_id": "13547107",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/thumbtack/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Parameter defines the words to search for in the reviews, like Thumbtack's **Search reviews** box (e.g., chandelier).  |
| `num` | string |  | Parameter defines the maximum number of reviews to return. 10 (default) returns 10 reviews. Maximum number of reviews to return is 50.  |
| `start` | string |  | Parameter defines the result offset. It skips the given number of reviews. It's used for pagination (e.g., 0 (default) is the first page of reviews, 10 is the 2nd page with the default num, 20 is the 3rd page, etc.).  |
| `sort_by` | string |  | Parameter defines the order of the reviews. Available options: mostRelevant - Most relevant (default) highestRated - Highest rated lowestRated - Lowest rated newestFirst - Newest first oldestFirst - Oldest first…  |
| `topic_id` | string |  | Parameter defines the topics of the reviews to show, like Thumbtack's **Read reviews that mention** buttons. Use the id of topics in our JSON response (e.g., electric). To show the reviews that mention any of several…  |
| `service_id` | string | yes | Parameter defines the Thumbtack ID of the pro's service. It's the number at the end of the profile URL: in https://www.thumbtack.com/ny/new-york/electrical-repairs/magnetic-electric/service/433261079401029632, the…  |
| `category_id` | string | yes | Parameter defines the Thumbtack ID of the service to show the reviews for, like the service selected on Thumbtack's profile pages (e.g., 135471073929404729 for Lighting Installation). Thumbtack Search API results have…  |

## Details

This API returns customer reviews, ratings, and project feedback for professionals on Thumbtack. Requests require a service identifier and can take optional category filters, keywords, and topic parameters. Responses support pagination and sorting by relevance, date, or score.

### Use cases

- Analyze customer sentiment for home service providers across specific trade categories.
- Monitor feedback and ratings for local contractors to evaluate market competition.
- Filter reviews using project keywords to verify a provider's experience with specific tasks.
- Track customer ratings and response history for service providers over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/thumbtack/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "13547107", "service_id": "433261079401029632"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `service_id` | string | Yes | Parameter defines the Thumbtack ID of the pro's service. It's the number at the end of the profile URL: in https://www.thumbtack.com/ny/new-york/electrical-repairs/magnetic-electric/service/433261079401029632, the service ID is 433261079401029632. Thumbtack Search API results have it in service_id. |
| `category_id` | string | Yes | Parameter defines the Thumbtack ID of the service to show the reviews for, like the service selected on Thumbtack's profile pages (e.g., 135471073929404729 for Lighting Installation). Thumbtack Search API results have it in category_id, and profile URLs opened from Thumbtack's search results in their category_pk parameter. |
| `sort_by` | string | No | Parameter defines the order of the reviews. Available options: mostRelevant - Most relevant (default) highestRated - Highest rated lowestRated - Lowest rated newestFirst - Newest first oldestFirst - Oldest first **sort_by can't be used with q or topic_id. Like on Thumbtack, reviews that match a search or topics are sorted by relevance.** |
| `q` | string | No | Parameter defines the words to search for in the reviews, like Thumbtack's **Search reviews** box (e.g., chandelier). |
| `topic_id` | string | No | Parameter defines the topics of the reviews to show, like Thumbtack's **Read reviews that mention** buttons. Use the id of topics in our JSON response (e.g., electric). To show the reviews that mention any of several topics, separate them with commas (e.g., electric,install). **With q, the reviews mention the topics or the search query.** |
| `start` | string | No | Parameter defines the result offset. It skips the given number of reviews. It's used for pagination (e.g., 0 (default) is the first page of reviews, 10 is the 2nd page with the default num, 20 is the 3rd page, etc.). |
| `num` | string | No | Parameter defines the maximum number of reviews to return. 10 (default) returns 10 reviews. Maximum number of reviews to return is 50. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "error": "Thumbtack hasn't returned any reviews for this query.",
  "search_information": {
    "reviews_results_state": "Fully empty"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:35:10 UTC",
    "id": "6b315a5e26e019bfb6954df6",
    "json_endpoint": "https://serpapi.com/searches/zmr6sHd_dTtw4JjKDQGGzXAS9Ae0zjM5BtVhbBIRpwU/6b315a5e26e019bfb6954df6.json",
    "markdown_endpoint": "https://serpapi.com/searches/zmr6sHd_dTtw4JjKDQGGzXAS9Ae0zjM5BtVhbBIRpwU/6b315a5e26e019bfb6954df6.md",
    "prettify_html_file": "https://serpapi.com/searches/zmr6sHd_dTtw4JjKDQGGzXAS9Ae0zjM5BtVhbBIRpwU/6b315a5e26e019bfb6954df6.prettify",
    "processed_at": "2026-12-27 18:35:10 UTC",
    "raw_html_file": "https://serpapi.com/searches/zmr6sHd_dTtw4JjKDQGGzXAS9Ae0zjM5BtVhbBIRpwU/6b315a5e26e019bfb6954df6.html",
    "status": "Success",
    "thumbtack_reviews_url": "https://app.thumbtack.com/graphql",
    "total_time_taken": 0.53
  },
  "search_parameters": {
    "category_id": "13547107",
    "engine": "thumbtack_reviews",
    "service_id": "433261079401029632"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `error` | Message describing why no review data was returned for the query. |
| `search_information.reviews_results_state` | Status indicating whether the review result set contains items or is empty. |
| `search_metadata.id` | Unique identifier assigned to the query request. |
| `search_metadata.status` | Execution status of the review search request. |
| `search_metadata.total_time_taken` | Time in seconds taken to process the query and gather results. |
| `search_parameters.engine` | Identifier of the platform engine used to search reviews. |
| `search_parameters.service_id` | Unique Thumbtack identifier for the professional's service profile. |
| `search_parameters.category_id` | Unique Thumbtack identifier for the specific service category. |

### Notes

- The service_id corresponds to the numeric identifier located at the end of a professional's Thumbtack service profile URL.
- Sorting via sort_by is disabled when using keyword queries (q) or topic filters (topic_id), which sort by relevance automatically.
- Pagination uses start as the zero-indexed offset and num as the limit, with a maximum of 50 reviews per request.
- If a profile or query contains no matching feedback, the API populates an error field and marks reviews_results_state as Fully empty.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/thumbtack/reviews.json`](../../../catalog/models/thumbtack/reviews.json) · Store page: https://www.sandbase.ai/model/thumbtack/reviews
