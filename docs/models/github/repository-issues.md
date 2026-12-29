# GitHub Repository Issues API: pricing, parameters and code examples

`github/repository-issues` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Frepository-issues#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

List a GitHub repository's issues and pull requests by repository URL (GitHub lists pull requests as issues), with each one's author, state, labels, counts and body. Filter by state, sort and last-activity date.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-issues#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-issues#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/repository-issues", "url": "https://github.com/openai/whisper"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/repository-issues', {'url': 'https://github.com/openai/whisper'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/repository-issues", {
  "url": "https://github.com/openai/whisper"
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
	result, err := c.Run(ctx, "github/repository-issues", sandbase.Params{
		"url": "https://github.com/openai/whisper",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/repository-issues` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | GitHub repository URL, e.g. https://github.com/openai/whisper.  |
| `page` | integer |  | 1-based page of issues. Request page + 1 while hasMore is true. default `1`; range 1– |
| `sort` | string |  | Sort by creation date, last update, or number of comments. Defaults to opened. one of: `created`, `updated`, `comments` |
| `limit` | integer |  | Rows per page, 1-100 (GitHub's own page-size limit). Keep it the same while walking pages, because it sets the page size. default `100`; range 1–100 |
| `order` | string |  | Sort direction. Defaults to desc. one of: `desc`, `asc` |
| `since` | string |  | Only issues last-active on or after this date (YYYY-MM-DD).  |
| `state` | string |  | Which issues to list. Defaults to open. one of: `open`, `closed`, `all` |

## Details

List a GitHub repository's issues and pull requests by repository URL (GitHub lists pull requests as issues), with each one's author, state, labels, counts and body. Filter by state, sort and last-activity date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "github/repository-issues", "url": "https://github.com/openai/whisper"}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | GitHub repository URL, e.g. https://github.com/openai/whisper. |
| `limit` | integer | No | Rows per page, 1-100 (GitHub's own page-size limit). Keep it the same while walking pages, because it sets the page size. Default `100`. |
| `order` | string | No | Sort direction. Defaults to desc. One of: `desc`, `asc`. |
| `page` | integer | No | 1-based page of issues. Request page + 1 while hasMore is true. Default `1`. |
| `since` | string | No | Only issues last-active on or after this date (YYYY-MM-DD). |
| `sort` | string | No | Sort by creation date, last update, or number of comments. Defaults to opened. One of: `created`, `updated`, `comments`. |
| `state` | string | No | Which issues to list. Defaults to open. One of: `open`, `closed`, `all`. |

### Pricing

Billed at the actual cost of each call, about $0.0012 per request. A call can cost more when the first data source fails and another one answers. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/github/repository-issues.json`](../../../catalog/models/github/repository-issues.json) · Store page: https://www.sandbase.ai/model/github/repository-issues
