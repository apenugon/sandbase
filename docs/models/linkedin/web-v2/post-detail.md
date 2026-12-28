# LinkedIn Post or Article Detail API: pricing, parameters and code examples

`linkedin/web-v2/post-detail` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/linkedin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Fweb-v2%2Fpost-detail#inspect)

**Price:** $0.008 per call · **Modes:** sync

Returns content and metadata for a LinkedIn post or article using its web address. Works with both standard post and pulse article links.

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/web-v2/post-detail", "url": "https://www.linkedin.com/posts/...-activity-...-xxxx"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/web-v2/post-detail', {'url': 'https://www.linkedin.com/posts/...-activity-...-xxxx'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/web-v2/post-detail", {
  "url": "https://www.linkedin.com/posts/...-activity-...-xxxx"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "linkedin/web-v2/post-detail", sandbase.Params{
		"url": "https://www.linkedin.com/posts/...-activity-...-xxxx",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/web-v2/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Full post or article URL (both /posts/... and /pulse/... are  |

## Details

Fetch detailed information about a LinkedIn post or article by supplying its link in `url`.

### Use cases

- Retrieve LinkedIn post metadata and content from post URLs.
- Inspect LinkedIn Pulse articles directly from article links.
- Integrate public LinkedIn post details into external dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/web-v2/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/posts/...-activity-...-xxxx"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Full post or article URL (both /posts/... and /pulse/... are |

### Notes

- Supports both `/posts/...` and `/pulse/...` link formats in `url`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [LinkedIn Company Posts](/apis/linkedin/web-v2/company-posts): Returns posts from a LinkedIn organization page using the company URL.
- [LinkedIn Company Profile](/apis/linkedin/web-v2/company-profile): Returns LinkedIn company profile details, including affiliated organizations, using a direct company page URL.
- [LinkedIn Job Details](/apis/linkedin/web-v2/job-detail): Returns detailed information for a specific LinkedIn job posting via its URL.

---
Machine-readable: [`catalog/models/linkedin/web-v2/post-detail.json`](../../../../catalog/models/linkedin/web-v2/post-detail.json) · Store page: https://www.sandbase.ai/model/linkedin/web-v2/post-detail
