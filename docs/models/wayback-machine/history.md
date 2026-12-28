# Wayback Machine History API: pricing, parameters and code examples

`wayback-machine/history` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/internet-archive.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wayback-machine%2Fhistory#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wayback-machine%2Fhistory#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wayback-machine%2Fhistory#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wayback-machine/history", "url": "https://www.firecrawl.dev/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wayback-machine/history', {'url': 'https://www.firecrawl.dev/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wayback-machine/history", {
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
	result, err := c.Run(ctx, "wayback-machine/history", sandbase.Params{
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

Same call via the path form: `POST /v1/api/wayback-machine/history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Url.  |
| `date` | string |  | Pattern: ^[0-9]{8}$.  |
| `limit` | number |  | Limit.  |

## Details

This API retrieves historical Wayback Machine archive snapshots for a specific URL, returning replay links, HTTP status codes, and the years archive data is available. It requires a webpage URL and optionally accepts a specific date in YYYYMMDD format or a limit on the number of snapshots returned.

### Use cases

- Retrieve the earliest indexed snapshots of a website to determine when a page first appeared online.
- Find the archived snapshot of a webpage closest to midnight UTC on a specific target date.
- Inspect historical HTTP status codes to see when a URL previously returned errors or redirects.
- Check which calendar years contain archived snapshots for a given URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wayback-machine/history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.firecrawl.dev/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Pattern: ^[0-9]{8}$. |
| `limit` | number | No | Limit. |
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
| `available_years[]` | List of calendar years with indexed snapshots recorded for the URL. |
| `captures[]` | Array of snapshot records matching the request criteria. |
| `captures[].archive_url` | Direct URL on web.archive.org used to replay the captured snapshot. |
| `captures[].status` | HTTP status code received by the crawler at the time of the capture. |
| `captures[].timestamp` | Capture time formatted as a 14-digit string in YYYYMMDDhhmmss UTC format. |
| `exact_date_match` | Match metadata for queries targeting a specific date, or null when retrieving oldest records. |
| `mode` | Query execution mode, such as "oldest". |
| `requested_date` | The target date passed in the request in YYYYMMDD format, or null if omitted. |
| `url` | The target page URL that was evaluated. |

### Notes

- The `date` parameter must be an 8-digit string formatted as YYYYMMDD.
- The `limit` parameter sets the number of snapshots returned, defaulting to 5 and capped at 20.
- Queries only evaluate the exact single page URL provided and do not crawl across subdomains or directories.
- To extract raw text or HTML from a specific snapshot, use [wayback-machine/content](/apis/wayback-machine/content).
- Data comes from Wayback Machine and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/history.json`](../../../catalog/models/wayback-machine/history.json) · Store page: https://www.sandbase.ai/model/wayback-machine/history
