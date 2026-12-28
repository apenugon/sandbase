# MCP Registry Server Search API: pricing, parameters and code examples

`mcp-registry/search` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fsearch#inspect)

**Price:** $0.006958 per run in this example (actual price may vary) · **Modes:** sync

Search Model Context Protocol servers by matching a keyword against server names, titles, and descriptions. Returns server metadata, versions, repository links, package install identifiers, and remote endpoints.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/search", "keyword": "playwright"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/search', {'keyword': 'playwright'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/search", {
  "keyword": "playwright"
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
	result, err := c.Run(ctx, "mcp-registry/search", sandbase.Params{
		"keyword": "playwright",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search word, such as “playwright” or “github”, up to 100 characters. In search it is matched against server names, titles and descriptions; in mcp_spaces it adds a topic. Required in search, optional elsewhere.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint queries servers listed in the official Model Context Protocol registry matching a query term. Each search inspects server names, titles, and descriptions, returning up to 20 results per page in name order. It requires a keyword string up to 100 characters and accepts an optional token for pagination.

### Use cases

- Find MCP tools that integrate with specific testing frameworks or developer services.
- Retrieve package registry identifiers and transports for automated local server setups.
- Inspect remote endpoint URLs for hosted streaming MCP server deployments.
- Audit version strings, code repositories, and software licenses across registry listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "playwright"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search word, such as “playwright” or “github”, up to 100 characters. In search it is matched against server names, titles and descriptions; in mcp_spaces it adds a topic. Required in search, optional elsewhere. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.pBAu5R0IjTCHMGUCvpXiUamheBwFv93LG-mFAAm-cu1QXcJuvIM5HDCQU6bsl3tmR1K3Mo6n8MRVdh2ZPu7e446TqjJjlScUxEdMEEGfUKbpkQD1VBeiGN7zSPNODypw61jJIGjfbd70v4dCg7sRcUa9B...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mcp_registry",
  "results": [
    {
      "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
      "collected_at": "2026-12-27T14:53:34+00:00",
      "description": "Autonomous exploratory QA agent for web apps — crawl, find bugs, verify fixes via Playwright.",
      "has_packages": true,
      "has_remotes": false,
      "homepage_url": "https://docs.monkeytest.ai/guides/mcp",
      "is_latest": true,
      "license": "Apache-2.0 / MIT",
      "name": "ai.monkeytest/monkeytester",
      "namespace": "ai.monkeytest",
      "packages": [
        {
          "identifier": "@monkeytestai/monkeytester",
          "registry_type": "npm",
          "transport": "stdio",
          "version": "0.7.2-beta.12"
        }
      ],
      "platform": "mcp_registry",
      "published_at": "2026-12-24T10:22:37+00:00",
      "rank": 1,
      "remotes": [],
      "repository_url": "https://github.com/monkeytestai/monkeytester",
      "source": "mcp_official",
      "status": "active",
      "title": "MonkeyTest AI Exploratory QA",
      "updated_at": "2026-12-24T10:22:37+00:00",
      "version": "0.7.2-beta.12"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Unique identifier of the server in namespace and name format. |
| `results[].title` | Human-readable display name of the server. |
| `results[].description` | Summary explaining the functionality and capabilities of the server. |
| `results[].version` | Release version string for the server record. |
| `results[].status` | Operational state indicator, such as active. |
| `results[].packages[].identifier` | Package name used to install the server from an ecosystem package registry. |
| `results[].packages[].transport` | Communication transport protocol used by the package, such as stdio. |
| `results[].remotes[].url` | Network address for connecting to a hosted remote server. |
| `results[].repository_url` | Direct URL to the source code repository. |
| `next_page_token` | Opaque token passed to the next request to fetch the subsequent page of results. |

### Notes

- The keyword parameter is required and accepts strings up to 100 characters.
- Results return up to 20 items per page sorted alphabetically by server name.
- Pass next_page_token into page_token in subsequent calls while keeping keyword unchanged.
- The final page of results omits next_page_token.

### Pricing

$0.006958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/search.json`](../../../catalog/models/mcp-registry/search.json) · Store page: https://www.sandbase.ai/model/mcp-registry/search
