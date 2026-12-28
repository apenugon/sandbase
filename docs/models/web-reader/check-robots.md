# Web Reader Robots.txt Crawler Check API: pricing, parameters and code examples

`web-reader/check-robots` · data API · Web Reader · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/web-reader.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=web-reader%2Fcheck-robots#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up crawler access permissions for a public web address based on the host site's robots.txt directives.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=web-reader%2Fcheck-robots#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=web-reader%2Fcheck-robots#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web-reader/check-robots", "url": "https://www.python.org/about/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('web-reader/check-robots', {'url': 'https://www.python.org/about/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("web-reader/check-robots", {
  "url": "https://www.python.org/about/"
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
	result, err := c.Run(ctx, "web-reader/check-robots", sandbase.Params{
		"url": "https://www.python.org/about/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/web-reader/check-robots` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Address to check, with its path, because the rules go by path. Only public http and https addresses on port 80 or 443, with no user name or password; private and local addresses are refused before any charge.  |

## Details

Check whether general web crawlers can read a target address according to the host site's robots.txt file. The request requires a full HTTP or HTTPS URL including the path to evaluate. The endpoint checks site rules without accessing the target page itself.

### Use cases

- Verify crawler permissions before indexing content from a target website.
- Audit internal web paths to confirm public pages remain accessible to search engines.
- Check whether automated data extraction is permitted on specific subdirectories.
- Validate access compliance across lists of external documentation links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/web-reader/check-robots" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.python.org/about/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Address to check, with its path, because the rules go by path. Only public http and https addresses on port 80 or 443, with no user name or password; private and local addresses are refused before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "check_robots",
  "platform": "web_reader",
  "results": {
    "is_allowed": true,
    "matched_path": "/about/",
    "platform": "web_reader",
    "robots_http_status": 200,
    "robots_url": "https://www.python.org/robots.txt",
    "rule_count": 2,
    "url": "https://www.python.org/about/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation executed for the request. |
| `results.is_allowed` | Indicates whether general crawlers are permitted to access the path. |
| `results.matched_path` | The URL path string evaluated against the robots.txt directives. |
| `results.robots_http_status` | The HTTP status code returned when retrieving the robots.txt file. |
| `results.robots_url` | The full address of the robots.txt file that was inspected. |
| `results.rule_count` | The number of matching directives applied during the check. |
| `results.url` | The original target address evaluated in the request. |

### Notes

- Requires a public HTTP or HTTPS address on port 80 or 443 with no embedded credentials.
- Private and local network addresses are rejected.
- Sites without an accessible robots.txt file are evaluated as allowed by default.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/web-reader/check-robots.json`](../../../catalog/models/web-reader/check-robots.json) · Store page: https://www.sandbase.ai/model/web-reader/check-robots
