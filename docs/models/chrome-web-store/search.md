# Chrome Web Store Extension and Theme Search API: pricing, parameters and code examples

`chrome-web-store/search` · data API · Chrome Web Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/chrome-web-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=chrome-web-store%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search extensions and themes on the Chrome Web Store using keywords and filter parameters. Returns item metadata including ratings, user counts, review numbers, and store links.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=chrome-web-store%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=chrome-web-store%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "chrome-web-store/search", "q": "adblock"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('chrome-web-store/search', {'q': 'adblock'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("chrome-web-store/search", {
  "q": "adblock"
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
	result, err := c.Run(ctx, "chrome-web-store/search", sandbase.Params{
		"q": "adblock",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/chrome-web-store/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Chrome Web Store search (e.g., adblock, dark mode, or password manager).  |
| `hl` | string |  | Parameter defines the language to use for the Chrome Web Store search. It's a two-letter language code (e.g., en (default) for English, de for German, or ja for Japanese). Head to the [Google languages…  |
| `num` | string |  | Parameter defines the maximum number of results to return, ranging from 1 to 100, with a default of 10 like on the Chrome Web Store. A page can have fewer results, or none, while more pages follow: the last page is the…  |
| `type` | string |  | Parameter defines the type of items to search for. By default, both extensions and themes are returned. Available options: extension - Extensions theme - Themes  |
| `featured` | string |  | Parameter defines whether to only return items with the Featured badge of the Chrome Web Store. It can be set to true or false (default).  |
| `min_rating` | string |  | Parameter defines the minimum rating of the items, like the rating filter of the Chrome Web Store. Available options: 5 - 5 stars 4 - 4 stars and up 3 - 3 stars and up 2 - 2 stars and up  |
| `next_page_token` | string |  | Parameter defines the next page token. It is used for retrieving the next page of results. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token  |
| `established_publisher` | string |  | Parameter defines whether to only return items from established publishers, publishers whose identity is verified by the Chrome Web Store. It can be set to true or false (default).  |

## Details

This API retrieves Chrome Web Store catalog entries matching a text query. It delivers extension and theme metadata such as store identifiers, installation counts, star ratings, and badge statuses. Requests require a search keyword and support optional filters for language, rating thresholds, and item categories.

### Use cases

- Track competitor rank positions and active user metrics across browser extension categories.
- Monitor user ratings and review volume for specific browser add-ons over time.
- Discover verified extensions that meet a minimum star rating threshold.
- Audit extension descriptions and metadata across different language locales.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/chrome-web-store/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hl": "en", "q": "adblock"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Chrome Web Store search (e.g., adblock, dark mode, or password manager). |
| `hl` | string | No | Parameter defines the language to use for the Chrome Web Store search. It's a two-letter language code (e.g., en (default) for English, de for German, or ja for Japanese). Head to the [Google languages page](https://serpapi.com/google-languages) for a full list of supported Google languages. |
| `type` | string | No | Parameter defines the type of items to search for. By default, both extensions and themes are returned. Available options: extension - Extensions theme - Themes |
| `min_rating` | string | No | Parameter defines the minimum rating of the items, like the rating filter of the Chrome Web Store. Available options: 5 - 5 stars 4 - 4 stars and up 3 - 3 stars and up 2 - 2 stars and up |
| `featured` | string | No | Parameter defines whether to only return items with the Featured badge of the Chrome Web Store. It can be set to true or false (default). |
| `established_publisher` | string | No | Parameter defines whether to only return items from established publishers, publishers whose identity is verified by the Chrome Web Store. It can be set to true or false (default). |
| `num` | string | No | Parameter defines the maximum number of results to return, ranging from 1 to 100, with a default of 10 like on the Chrome Web Store. A page can have fewer results, or none, while more pages follow: the last page is the one without serpapi_pagination. |
| `next_page_token` | string | No | Parameter defines the next page token. It is used for retrieving the next page of results. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic_results": [
    {
      "category": "productivity/workflow",
      "description": "Block ads on YouTube and your favorite sites for free",
      "extension_id": "gighmmpiobklfepjocnamgkkbiglidom",
      "feature_image": "https://lh3.googleusercontent.com/3WssruYpy1oFSsMEQol5IZFGPYI7uYgwfekPl85NqKaUxu2bJsveNdO9oII2fYeBgznWbL-X5AtBidNa9ddFowwd7pM",
      "link": "https://chromewebstore.google.com/detail/gighmmpiobklfepjocnamgkkbiglidom",
      "position": 1,
      "rating": 3.9,
      "reviews": 290320,
      "thumbnail": "https://lh3.googleusercontent.com/mgNKV-3VMXD556WVUiWSbcukQQN-il4Zlqq03efTjG2B5j9YP7Fxr3idTQ_G0JFD7E6o4TMwvTQTleDn_8UdFLf5VQ",
      "title": "AdBlock — block ads across the web",
      "type": "extension",
      "users": 60000000,
      "verified": true,
      "website": "http://getadblock.com/"
    }
  ],
  "search_information": {
    "total_results": 227
  },
  "search_metadata": {
    "chrome_web_store_url": "https://chromewebstore.google.com/search/adblock?hl=en",
    "created_at": "2026-12-27 18:33:55 UTC",
    "id": "6b315a132f42f214b5c309f5",
    "json_endpoint": "https://serpapi.com/searches/tlIEnNAWNvtkeuji9rlEwmkPBZYB-Ng2XcdeKHkc5HU/6b315a132f42f214b5c309f5.json",
    "markdown_endpoint": "https://serpapi.com/searches/tlIEnNAWNvtkeuji9rlEwmkPBZYB-Ng2XcdeKHkc5HU/6b315a132f42f214b5c309f5.md",
    "prettify_html_file": "https://serpapi.com/searches/tlIEnNAWNvtkeuji9rlEwmkPBZYB-Ng2XcdeKHkc5HU/6b315a132f42f214b5c309f5.prettify",
    "processed_at": "2026-12-27 18:33:55 UTC",
    "raw_html_file": "https://serpapi.com/searches/tlIEnNAWNvtkeuji9rlEwmkPBZYB-Ng2XcdeKHkc5HU/6b315a132f42f214b5c309f5.html",
    "status": "Success",
    "total_time_taken": 0.55
  },
  "search_parameters": {
    "engine": "chrome_web_store",
    "hl": "en",
    "q": "adblock"
  },
  "serpapi_pagination": {
    "next": "https://serpapi.com/search.json?engine=chrome_web_store&hl=en&next_page_token=QWZtMEVRR29yWS1lTTRWTm12NEVvV0NqOWlEcTFnQU9Hb0hWLTh6NDRkZzctclMwOVltYWx6Y1lEMG5...",
    "next_page_token": "QWZtMEVRR29yWS1lTTRWTm12NEVvV0NqOWlEcTFnQU9Hb0hWLTh6NDRkZzctclMwOVltYWx6Y1lEMG5mNnFJblRRPT0="
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].extension_id` | Unique alphanumeric identifier assigned to the item on the Chrome Web Store. |
| `organic_results[].title` | Display name of the extension or theme. |
| `organic_results[].rating` | Average user rating score on a scale from 1 to 5. |
| `organic_results[].reviews` | Total count of ratings and reviews submitted for the item. |
| `organic_results[].users` | Estimated total number of active installations. |
| `organic_results[].category` | Store category path assigned to the item. |
| `organic_results[].verified` | Indicates whether the account identity has completed store verification. |
| `search_information.total_results` | Total number of store listings matching the query. |
| `serpapi_pagination.next_page_token` | Token used in subsequent requests to retrieve the next page of results. |

### Notes

- Provide search terms through the q parameter, with optional filtering for extension or theme types.
- Result counts per request default to 10 and accept values from 1 to 100 via the num parameter.
- Pagination advances by supplying the next_page_token value in subsequent requests.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/chrome-web-store/search.json`](../../../catalog/models/chrome-web-store/search.json) · Store page: https://www.sandbase.ai/model/chrome-web-store/search
