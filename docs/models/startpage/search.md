# Startpage Web Search Results API: pricing, parameters and code examples

`startpage/search` · data API · Startpage · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/startpage.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=startpage%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Startpage and retrieve organic web results, snippets, source URLs, and pagination details for a text query.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=startpage%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=startpage%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "startpage/search", "q": "Coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('startpage/search', {'q': 'Coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("startpage/search", {
  "q": "Coffee"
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
	result, err := c.Run(ctx, "startpage/search", sandbase.Params{
		"q": "Coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/startpage/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Startpage search (e.g., coffee, or site: and other search operators).  |
| `date` | string |  | Parameter defines how recent the results must be, like Startpage's "Any time" filter. Results of any date are returned when it isn't set. Available options: d - Past day w - Past week m - Past month y - Past year  |
| `page` | string |  | Parameter defines the page of results to return, from 1 (default) to 29 (e.g., 2 is the 2nd page of results). Startpage returns up to 10 results per page.  |
| `region` | string |  | Parameter defines the region of the results, like Startpage's Region filter setting (e.g., en_US for the United States in English, de_DE for Germany, or en-GB_GB for the United Kingdom). Startpage searches all regions…  |
| `language` | string |  | Parameter defines the language of the results, like Startpage's Search language setting (e.g., english, deutsch, italiano, or nihongo). It defaults to english. Head to the [Startpage languages…  |
| `safe_search` | string |  | Parameter defines the level of filtering for adult content, like Startpage's Safe search setting. It defaults to moderate, like on Startpage. Available options: off - Off moderate - Moderate (default) strict - Strict  |

## Details

This endpoint returns organic search results and metadata from Startpage based on a provided query string. Users can customize searches using language codes, regional targeting, safe search filtering, and date constraints. Results include titles, page snippets, ranking positions, and direct links.

### Use cases

- Track keyword ranking positions across different regions and languages.
- Collect web snippets and reference links for automated research workflows.
- Monitor brand visibility and mentions across organic search listings.
- Gather domain URLs and metadata for competitive analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/startpage/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"language": "english", "q": "Coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Startpage search (e.g., coffee, or site: and other search operators). |
| `region` | string | No | Parameter defines the region of the results, like Startpage's Region filter setting (e.g., en_US for the United States in English, de_DE for Germany, or en-GB_GB for the United Kingdom). Startpage searches all regions (all) when it isn't set. Head to the [Startpage regions page](https://serpapi.com/startpage-regions) for a full list of supported regions. |
| `language` | string | No | Parameter defines the language of the results, like Startpage's Search language setting (e.g., english, deutsch, italiano, or nihongo). It defaults to english. Head to the [Startpage languages page](https://serpapi.com/startpage-languages) for a full list of supported languages. |
| `safe_search` | string | No | Parameter defines the level of filtering for adult content, like Startpage's Safe search setting. It defaults to moderate, like on Startpage. Available options: off - Off moderate - Moderate (default) strict - Strict |
| `date` | string | No | Parameter defines how recent the results must be, like Startpage's "Any time" filter. Results of any date are returned when it isn't set. Available options: d - Past day w - Past week m - Past month y - Past year |
| `page` | string | No | Parameter defines the page of results to return, from 1 (default) to 29 (e.g., 2 is the 2nd page of results). Startpage returns up to 10 results per page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic_results": [
    {
      "displayed_link": "https://en.wikipedia.org › wiki › Coffee",
      "favicon": "https://serpapi.com/images/i/iVBORw0KGgoAAAANSUhEUgAAABwAAAAcCAAAAABXZoBIAAAAnklEQVR4AeTNIQiDQABG4b-u17X1aF6PK3YEO9iMJqPVau82y4FgMezS0oVLhqsHtrcqeqzDXv3CEz_6...",
      "link": "https://en.wikipedia.org/wiki/Coffee",
      "position": 1,
      "snippet": "Coffee is a beverage brewed from roasted, ground coffee beans. Dark-colored and bitter, coffee has a stimulating effect on humans due to its caffeine content...",
      "snippet_highlighted_words": [
        "Coffee"
      ],
      "source": "Wikipedia",
      "title": "Coffee - Wikipedia"
    }
  ],
  "search_information": {
    "organic_results_state": "Results for exact spelling",
    "query_displayed": "Coffee"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:34 UTC",
    "id": "6b315a3a26e019eaee4ca3d9",
    "json_endpoint": "https://serpapi.com/searches/hLbM2Syd7pXyqAsQ5iv9tTIGctY74AqtPlsfudhSGjc/6b315a3a26e019eaee4ca3d9.json",
    "markdown_endpoint": "https://serpapi.com/searches/hLbM2Syd7pXyqAsQ5iv9tTIGctY74AqtPlsfudhSGjc/6b315a3a26e019eaee4ca3d9.md",
    "processed_at": "2026-12-27 18:34:34 UTC",
    "raw_html_file": "https://serpapi.com/searches/hLbM2Syd7pXyqAsQ5iv9tTIGctY74AqtPlsfudhSGjc/6b315a3a26e019eaee4ca3d9.html",
    "startpage_url": "https://www.startpage.com/sp/search?query=Coffee&cat=web&language=english",
    "status": "Success",
    "total_time_taken": 1.2
  },
  "search_parameters": {
    "engine": "startpage",
    "language": "english",
    "q": "Coffee"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=startpage&language=english&page=2&q=Coffee",
    "other_pages": {
      "2": "https://serpapi.com/search.json?engine=startpage&language=english&page=2&q=Coffee",
      "3": "https://serpapi.com/search.json?engine=startpage&language=english&page=3&q=Coffee",
      "4": "https://serpapi.com/search.json?engine=startpage&language=english&page=4&q=Coffee",
      "5": "https://serpapi.com/search.json?engine=startpage&language=english&page=5&q=Coffee"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].position` | The numeric ranking order of the result on the page. |
| `organic_results[].title` | The title of the web page. |
| `organic_results[].link` | The target URL of the search result. |
| `organic_results[].displayed_link` | The formatted URL path shown in the search snippet. |
| `organic_results[].snippet` | The text excerpt describing the contents of the page. |
| `organic_results[].source` | The name of the website or publisher. |
| `search_information.query_displayed` | The search term processed by the search engine. |
| `serpapi_pagination.current` | The active page number of the search output. |

### Notes

- Pagination is controlled via the `page` parameter, accepting values from 1 to 29 with up to 10 items per page.
- The `date` parameter filters results by recency using `d` (past day), `w` (past week), `m` (past month), or `y` (past year).
- Adult content filtering is configured via `safe_search` with options `off`, `moderate`, or `strict`.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/startpage/search.json`](../../../catalog/models/startpage/search.json) · Store page: https://www.sandbase.ai/model/startpage/search
