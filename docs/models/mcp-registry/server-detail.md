# MCP Registry Server Details API: pricing, parameters and code examples

`mcp-registry/server-detail` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fserver-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, package installation targets, repository links, and endpoint configurations for a specified MCP server.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fserver-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fserver-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/server-detail", "server_name": "io.github.microsoft/playwright-mcp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/server-detail', {'server_name': 'io.github.microsoft/playwright-mcp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/server-detail", {
  "server_name": "io.github.microsoft/playwright-mcp"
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
	result, err := c.Run(ctx, "mcp-registry/server-detail", sandbase.Params{
		"server_name": "io.github.microsoft/playwright-mcp",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/server-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `version` | string |  | Version number, such as 0.0.41, from server_versions; the latest when left out. A version that does not exist returns an empty result.  |
| `server_name` | string | yes | Full server name, such as io.github.microsoft/playwright-mcp: the name on any row. A server that does not exist returns an empty result.  |

## Details

This endpoint returns detailed specifications for a single Model Context Protocol (MCP) server, including its installable packages, remote endpoints, and licensing information. Requests require the full server name and accept an optional version string. Omitting the version returns the latest release.

### Use cases

- Check package identifiers and transport methods before adding a server to an environment.
- Retrieve repository URLs and active status values for integration auditing.
- Inspect release versions and licensing terms for software compliance.
- Verify whether a server relies on stdio package distributions or remote endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/server-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"server_name": "io.github.microsoft/playwright-mcp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `server_name` | string | Yes | Full server name, such as io.github.microsoft/playwright-mcp: the name on any row. A server that does not exist returns an empty result. |
| `version` | string | No | Version number, such as 0.0.41, from server_versions; the latest when left out. A version that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "server_detail",
  "platform": "mcp_registry",
  "results": {
    "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
    "collected_at": "2026-12-27T14:53:32+00:00",
    "description": "Playwright Tools for MCP",
    "has_packages": true,
    "has_remotes": false,
    "is_latest": true,
    "license": "Apache-2.0 / MIT",
    "name": "io.github.microsoft/playwright-mcp",
    "namespace": "io.github.microsoft",
    "packages": [
      {
        "identifier": "@playwright/mcp",
        "registry_type": "npm",
        "transport": "stdio",
        "version": "0.0.86"
      }
    ],
    "platform": "mcp_registry",
    "published_at": "2026-11-18T18:58:24+00:00",
    "remotes": [],
    "repository_url": "https://github.com/microsoft/playwright-mcp",
    "source": "mcp_official",
    "status": "active",
    "title": "io.github.microsoft/playwright-mcp",
    "updated_at": "2026-11-18T18:58:24+00:00",
    "version": "0.0.86"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Full identifier of the MCP server. |
| `results.description` | Summary of the server's functionality. |
| `results.version` | Version number returned for this record. |
| `results.is_latest` | Indicates whether this record represents the most recent release. |
| `results.status` | Operational status flag of the registry entry. |
| `results.license` | Software license under which the server code is distributed. |
| `results.repository_url` | Direct link to the source code repository. |
| `results.packages[].identifier` | Package manager package name used for installation. |
| `results.packages[].transport` | Communication protocol used by the package, such as stdio. |

### Notes

- Provide the full server name, such as namespace/name, in the server_name parameter.
- When version is omitted, the response defaults to the latest release.
- Queries for non-existent server names or version numbers return an empty result.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/server-detail.json`](../../../catalog/models/mcp-registry/server-detail.json) · Store page: https://www.sandbase.ai/model/mcp-registry/server-detail
