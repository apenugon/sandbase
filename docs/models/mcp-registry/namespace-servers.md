# MCP Registry Servers by Namespace API: pricing, parameters and code examples

`mcp-registry/namespace-servers` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fnamespace-servers#inspect)

**Price:** $0.006958 per run in this example (actual price may vary) · **Modes:** sync

List Model Context Protocol (MCP) servers sharing a specific reverse-domain namespace prefix. Returns server metadata, remote endpoints, and repository links up to 20 records per page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fnamespace-servers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fnamespace-servers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/namespace-servers", "namespace": "ai.smithery"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/namespace-servers', {'namespace': 'ai.smithery'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/namespace-servers", {
  "namespace": "ai.smithery"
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
	result, err := c.Run(ctx, "mcp-registry/namespace-servers", sandbase.Params{
		"namespace": "ai.smithery",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/namespace-servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `namespace` | string | yes | Namespace prefix written as a reversed domain, such as ai.smithery or io.github..  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint retrieves MCP servers categorized under a designated reverse-domain namespace prefix, such as an organization or domain identifier. Users provide the target namespace string and an optional pagination token to browse multiple pages. The response provides structured server details, versioning information, and connection endpoints.

### Use cases

- Discover all MCP servers hosted or released by a specific provider.
- Audit software licenses and repository links across an organization's MCP offerings.
- Extract remote connection endpoints for automated tool configuration.
- Track version releases and package availability for an entire provider namespace.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/namespace-servers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"namespace": "ai.smithery"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `namespace` | string | Yes | Namespace prefix written as a reversed domain, such as ai.smithery or io.github.. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "namespace_servers",
  "count": 20,
  "next_page_token": "pt1.7pqLTQ_qe3rIhFpVyYiUC-b2dgtnIaeZrIDHFwUHa2Be-o1b-iswAB0Afd3SdgrGZSsOAz1b67e14t3t0j0Scauc5cphve3dMQaD3cv5d5MeaNBpzw51zpT76o8SOzGVXQCbH8fx4B-JWXoAWproq0WeB...",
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
      "description": "Track Bilibili creators and get the latest updates on videos, dynamics, and articles. Fetch user p…",
      "has_packages": false,
      "has_remotes": true,
      "is_latest": true,
      "license": "Apache-2.0 / MIT",
      "name": "ai.smithery/222wcnm-bilistalkermcp",
      "namespace": "ai.smithery",
      "packages": [],
      "platform": "mcp_registry",
      "published_at": "2025-10-02T06:57:33+00:00",
      "rank": 1,
      "remotes": [
        {
          "type": "streamable-http",
          "url": "https://server.smithery.ai/@222wcnm/bilistalkermcp/mcp"
        }
      ],
      "repository_url": "https://github.com/222wcnm/BiliStalkerMCP",
      "source": "mcp_official",
      "status": "active",
      "title": "ai.smithery/222wcnm-bilistalkermcp",
      "updated_at": "2025-10-02T06:57:33+00:00",
      "version": "1.15.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of server records returned in the current page. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of results. |
| `pagination.has_more` | A boolean indicating whether additional results exist beyond the current page. |
| `results[].name` | The full identifier of the MCP server, including its namespace and server slug. |
| `results[].namespace` | The reverse-domain namespace prefix associated with the server. |
| `results[].version` | The current release version string of the server. |
| `results[].repository_url` | The source code repository URL for the MCP server. |
| `results[].remotes[].url` | The network address used to connect to the streamable HTTP server endpoint. |

### Notes

- Specify the namespace as a reverse domain string, such as ai.smithery.
- Results contain 20 records per page.
- Pass next_page_token as page_token to retrieve subsequent pages.
- Retain attribution and license information when storing or displaying retrieved server records.

### Pricing

$0.006958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/namespace-servers.json`](../../../catalog/models/mcp-registry/namespace-servers.json) · Store page: https://www.sandbase.ai/model/mcp-registry/namespace-servers
