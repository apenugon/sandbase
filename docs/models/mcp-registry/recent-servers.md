# MCP Registry Recently Changed Servers API: pricing, parameters and code examples

`mcp-registry/recent-servers` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Frecent-servers#inspect)

**Price:** $0.006958 per run in this example (actual price may vary) · **Modes:** sync

List Model Context Protocol servers ordered by their latest modification timestamp. Pass an optional page token to retrieve subsequent pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Frecent-servers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Frecent-servers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/recent-servers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/recent-servers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/recent-servers", {});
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
	result, err := c.Run(ctx, "mcp-registry/recent-servers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/recent-servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns Model Context Protocol servers sorted by their most recent modification time, returning twenty items per page. The output includes server metadata, descriptions, version numbers, package specifications, and connection endpoints. Callers provide an optional page token parameter to fetch additional result pages.

### Use cases

- Track newly modified or refreshed MCP tools appearing in the registry.
- Sync an internal catalog of MCP servers with the latest registry changes.
- Audit recent license and package specification adjustments across ecosystem connectors.
- Discover newly released integrations and capabilities available for AI agents.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/recent-servers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recent_servers",
  "count": 20,
  "next_page_token": "pt1.szLlFdp3ZLzHhwGoAwaBbVqbDaOH9aSsAAGGm7GvGkUlITtEGUL5VYmfS_AK5EIvNkYzEEbwYCiBNyxzlaZF52Si-fbgS57ERWJdDZFUp5cNQztjEzKJBfApOLsUISAQpXpxnRsz6Mw6n25nXvylwnlB5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mcp_registry",
  "results": [
    {
      "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
      "collected_at": "2026-12-27T14:53:38+00:00",
      "description": "Search 760+ health & wellness podcasts that accept guests, and claim or update your show.",
      "has_packages": false,
      "has_remotes": true,
      "homepage_url": "https://findmeapodcast.com/for-agents/podcast-mcp-server-and-api/",
      "is_latest": true,
      "license": "Apache-2.0 / MIT",
      "name": "com.findmeapodcast/mcp",
      "namespace": "com.findmeapodcast",
      "packages": [],
      "platform": "mcp_registry",
      "published_at": "2026-12-27T14:29:49+00:00",
      "rank": 1,
      "remotes": [
        {
          "type": "streamable-http",
          "url": "https://mcp.findmeapodcast.com/mcp"
        }
      ],
      "source": "mcp_official",
      "status": "active",
      "title": "Find Me A Podcast",
      "updated_at": "2026-12-27T14:29:49+00:00",
      "version": "1.0.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | The unique identifier or namespace path of the server. |
| `results[].title` | The human-readable display title of the server. |
| `results[].description` | A summary of the functionality provided by the server. |
| `results[].version` | The current release version string. |
| `results[].license` | The software license applied to the server. |
| `results[].updated_at` | The timestamp indicating when the registry record was last modified. |
| `results[].remotes[].url` | The network endpoint URL used to connect to streamable remote instances. |
| `results[].packages[].identifier` | The package name found in the corresponding package manager registry. |
| `next_page_token` | The pagination cursor token to pass in the subsequent query. |

### Notes

- Leave page_token omitted on the first call, then pass next_page_token exactly as returned to fetch subsequent pages.
- Responses return up to 20 servers per call, sorted with the newest changes first.
- The final page omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.006958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/recent-servers.json`](../../../catalog/models/mcp-registry/recent-servers.json) · Store page: https://www.sandbase.ai/model/mcp-registry/recent-servers
