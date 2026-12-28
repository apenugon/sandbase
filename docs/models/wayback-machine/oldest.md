# Wayback Machine Oldest API: pricing, parameters and code examples

`wayback-machine/oldest` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/internet-archive.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wayback-machine%2Foldest#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Find when a website first appeared in the Internet Archive, or get its oldest archived page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wayback-machine%2Foldest#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wayback-machine%2Foldest#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wayback-machine/oldest", "url": "https://www.firecrawl.dev/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wayback-machine/oldest', {'url': 'https://www.firecrawl.dev/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wayback-machine/oldest", {
  "url": "https://www.firecrawl.dev/"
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
	result, err := c.Run(ctx, "wayback-machine/oldest", sandbase.Params{
		"url": "https://www.firecrawl.dev/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wayback-machine/oldest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Url.  |

## Details

The Wayback Machine Oldest API returns the earliest indexed snapshot of a webpage stored in the Internet Archive. It accepts a single target URL and returns metadata alongside a direct link to the oldest recorded capture. If you need a comprehensive list of all captures across time instead of just the earliest, use the [wayback-machine/history](/apis/wayback-machine/history) API.

### Use cases

- Determine the earliest recorded date a domain or specific web page was indexed online.
- Retrieve the original launch content and initial layout of a website.
- Verify historical existence and branding of a business during legal or background investigations.
- Establish chronological timelines for content publication or prior art research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wayback-machine/oldest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.firecrawl.dev/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_years": [
    2024
  ],
  "captures": [
    {
      "archive_url": "https://web.archive.org/web/20240413234824/https://www.firecrawl.dev/",
      "status": 200,
      "timestamp": "20240413234824"
    }
  ],
  "exact_date_match": null,
  "mode": "oldest",
  "requested_date": null,
  "url": "https://www.firecrawl.dev/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `url` | The normalized URL that was queried. |
| `mode` | The search mode used for the query, returning 'oldest' for this endpoint. |
| `available_years[]` | A four-digit integer representing a calendar year containing at least one snapshot for this URL. |
| `captures[].archive_url` | The full Wayback Machine replay URL pointing directly to the archived capture. |
| `captures[].status` | The HTTP status code recorded when the target URL was captured, such as 200. |
| `captures[].timestamp` | The capture timestamp formatted as a 14-character string in YYYYMMDDhhmmss format. |
| `exact_date_match` | Indicates if the capture matched a specific requested date, returning null for oldest queries. |
| `requested_date` | The specific target date passed in the query, returning null when requesting the oldest capture. |

### Notes

- The 'url' parameter must be a valid, fully qualified web address including the protocol (e.g., https://).
- The 'captures' array returns at most one snapshot representing the earliest available record.
- Navigating to the 'archive_url' in a browser may trigger an HTTP redirect if the original page redirected at capture time.
- To extract raw page text or HTML from a specific snapshot, use the [wayback-machine/content](/apis/wayback-machine/content) API.
- Data comes from Wayback Machine and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/oldest.json`](../../../catalog/models/wayback-machine/oldest.json) · Store page: https://www.sandbase.ai/model/wayback-machine/oldest
