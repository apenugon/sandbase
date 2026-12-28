# MCP Registry Server Version History API: pricing, parameters and code examples

`mcp-registry/server-versions` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fserver-versions#inspect)

**Price:** $0.007188 per run in this example (actual price may vary) · **Modes:** sync

List all historical versions of a specified Model Context Protocol server in reverse chronological order using its full server name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fserver-versions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fserver-versions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/server-versions", "server_name": "io.github.microsoft/playwright-mcp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/server-versions', {'server_name': 'io.github.microsoft/playwright-mcp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/server-versions", {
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
	result, err := c.Run(ctx, "mcp-registry/server-versions", sandbase.Params{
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

Same call via the path form: `POST /v1/api/mcp-registry/server-versions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `server_name` | string | yes | Full server name, such as io.github.microsoft/playwright-mcp: the name on any row. A server that does not exist returns an empty result.  |

## Details

This endpoint returns the complete version record for an MCP server, sorted newest first. Requests require a full server name and accept an optional result count limit. Each entry contains package identifiers, transport mechanisms, repository links, license information, and release timestamps.

### Use cases

- Track historical release timelines and version identifiers for a specific MCP server.
- Audit license declarations and repository links across past releases of a server.
- Verify whether a target server version is the latest active release.
- Inspect distribution package registries and transport protocols configured for each version.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/server-versions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"server_name": "io.github.microsoft/playwright-mcp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `server_name` | string | Yes | Full server name, such as io.github.microsoft/playwright-mcp: the name on any row. A server that does not exist returns an empty result. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "server_versions",
  "count": 14,
  "platform": "mcp_registry",
  "results": [
    {
      "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
      "collected_at": "2026-12-27T14:53:33+00:00",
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
      "rank": 1,
      "remotes": [],
      "repository_url": "https://github.com/microsoft/playwright-mcp",
      "source": "mcp_official",
      "status": "active",
      "title": "io.github.microsoft/playwright-mcp",
      "updated_at": "2026-11-18T18:58:24+00:00",
      "version": "0.0.86"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of version records returned in the response. |
| `results[].name` | Full identifier of the MCP server. |
| `results[].version` | Version string of the server entry. |
| `results[].is_latest` | Boolean flag indicating whether the record is the most recent version. |
| `results[].packages[].identifier` | Package manager identifier or package name for the server distribution. |
| `results[].packages[].transport` | Communication transport protocol supported by the package. |
| `results[].published_at` | Timestamp indicating when this version entered the registry. |
| `results[].license` | Software license associated with this version. |
| `results[].repository_url` | Web address of the source code repository. |

### Notes

- Provide the exact full server name, such as io.github.microsoft/playwright-mcp, in the server_name parameter.
- Querying a nonexistent server name returns an empty results list.
- The optional limit parameter restricts the maximum number of version records returned.

### Pricing

$0.007188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/server-versions.json`](../../../catalog/models/mcp-registry/server-versions.json) · Store page: https://www.sandbase.ai/model/mcp-registry/server-versions
