# MCP Registry Installable Packages API: pricing, parameters and code examples

`mcp-registry/package-servers` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fpackage-servers#inspect)

**Price:** $0.006958 per run in this example (actual price may vary) · **Modes:** sync

List installable Model Context Protocol servers distributed across package managers such as npm, PyPI, and OCI. Filter results by ecosystem type or query terms.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fpackage-servers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fpackage-servers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/package-servers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/package-servers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/package-servers", {});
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
	result, err := c.Run(ctx, "mcp-registry/package-servers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/package-servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search word, such as “playwright” or “github”, up to 100 characters. In search it is matched against server names, titles and descriptions; in mcp_spaces it adds a topic. Required in search, optional elsewhere.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `registry_type` | string |  | Where the package is published: npm, pypi, oci (container images), nuget or mcpb (MCP bundles). Leave it out for all.  |

## Details

This endpoint returns MCP servers distributed as local packages across registries like npm, PyPI, OCI, NuGet, and MCP bundles. Requests accept filters for package ecosystem and search terms. Results are returned in batches of 20 with pagination tokens.

### Use cases

- Discover local MCP servers installable through specific package managers like npm or PyPI.
- Locate MCP server packages matching specific integration keywords such as GitHub or Playwright.
- Extract transport protocol settings and container identifiers for local server setups.
- Audit licensing terms and repository URLs across available server packages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/package-servers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search word, such as “playwright” or “github”, up to 100 characters. In search it is matched against server names, titles and descriptions; in mcp_spaces it adds a topic. Required in search, optional elsewhere. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `registry_type` | string | No | Where the package is published: npm, pypi, oci (container images), nuget or mcpb (MCP bundles). Leave it out for all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "package_servers",
  "count": 20,
  "next_page_token": "pt1.I1btSrCZGuEn5RgCvF87UmnMh4xP-N2UDUN-dMEmLPBpcg998vxou7eoOzyHqw-bzpcosBEP_rOKCkXakwVe_YpX3gWsEWDufD0MbRgGqIS1CmuR41sI1rb2lHkF53ZjmJXYWUG4h9f0tgRyr8y4zSGIU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mcp_registry",
  "results": [
    {
      "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
      "collected_at": "2026-12-27T14:53:36+00:00",
      "description": "Cobblemon 1.8.4 facts: spawns, evolutions, drops, recipes, TMs, moves, add-ons. No network.",
      "has_packages": true,
      "has_remotes": false,
      "homepage_url": "https://pokerayou.academy/en/cobblemon-mcp-server/",
      "is_latest": true,
      "license": "Apache-2.0 / MIT",
      "name": "academy.pokerayou/cobblemon-data",
      "namespace": "academy.pokerayou",
      "packages": [
        {
          "identifier": "https://github.com/NYL3E/cobblemon-mcp/releases/download/v1.0.1/cobblemon-mcp-1.0.1.mcpb",
          "registry_type": "mcpb",
          "transport": "stdio"
        }
      ],
      "platform": "mcp_registry",
      "published_at": "2026-12-23T05:12:31+00:00",
      "rank": 1,
      "remotes": [],
      "repository_url": "https://github.com/NYL3E/cobblemon-mcp",
      "source": "mcp_official",
      "status": "active",
      "title": "Cobblemon data",
      "updated_at": "2026-12-23T05:12:31+00:00",
      "version": "1.0.1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of MCP server records returned in the current page. |
| `next_page_token` | The token to supply in the next request to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].name` | The unique name of the MCP server, including its namespace prefix. |
| `results[].packages[].identifier` | The package identifier or URL used to install the server. |
| `results[].packages[].registry_type` | The registry format hosting the package, such as npm, pypi, oci, nuget, or mcpb. |
| `results[].packages[].transport` | The communication transport protocol used by the package, such as stdio. |
| `results[].license` | The open-source or proprietary license under which the server is distributed. |
| `results[].repository_url` | The source code repository URL for the MCP server. |

### Notes

- Omit page_token on the first call, then pass next_page_token back unchanged for subsequent pages.
- The registry_type parameter accepts npm, pypi, oci, nuget, or mcpb, and defaults to all ecosystems when omitted.
- The keyword parameter supports search terms up to 100 characters matched across names, titles, and descriptions.
- Responses contain up to 20 records per page, and the final page omits next_page_token.

### Pricing

$0.006958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/package-servers.json`](../../../catalog/models/mcp-registry/package-servers.json) · Store page: https://www.sandbase.ai/model/mcp-registry/package-servers
