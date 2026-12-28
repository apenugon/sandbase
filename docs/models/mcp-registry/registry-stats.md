# MCP Registry Server Statistics API: pricing, parameters and code examples

`mcp-registry/registry-stats` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fregistry-stats#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Get aggregate statistics on MCP servers, including counts by transport protocol, package registry, and leading namespaces. The endpoint requires no input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fregistry-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fregistry-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/registry-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/registry-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/registry-stats", {});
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
	result, err := c.Run(ctx, "mcp-registry/registry-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/registry-stats` with the body above minus `model`.

## Details

This endpoint returns high-level metrics for the Model Context Protocol registry, such as total server counts, package installation totals, and remote endpoint counts. It breaks down server distributions across transport protocols, package managers, and top organizational namespaces. The request body is an empty JSON object.

### Use cases

- Monitor the overall growth and scale of public Model Context Protocol servers.
- Analyze the adoption share between transport protocols such as streamable HTTP and SSE.
- Track server distribution across package repositories such as npm and PyPI.
- Identify the largest developer namespaces contributing servers to the registry.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/registry-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "registry_stats",
  "platform": "mcp_registry",
  "results": {
    "as_of": "2026-12-27T14:53:39+00:00",
    "attribution": "Official Model Context Protocol Registry API (https://registry.modelcontextprotocol.io/v0.1/). Individual third-party MCP servers carry their own repository ...",
    "license": "Apache-2.0 / MIT",
    "package_server_count": 35449,
    "platform": "mcp_registry",
    "registry_types": [
      {
        "count": 24315,
        "name": "npm"
      }
    ],
    "remote_server_count": 78479,
    "server_count": 108008,
    "source": "mcp_official",
    "top_namespaces": [
      {
        "count": 4409,
        "namespace": "io.github.mrfentmen"
      }
    ],
    "transports": [
      {
        "count": 79700,
        "name": "streamable-http"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.server_count` | Total number of servers recorded in the registry. |
| `results.package_server_count` | Total number of servers distributed as installable packages. |
| `results.remote_server_count` | Total number of servers accessible through remote endpoints. |
| `results.registry_types[].name` | Name of the package repository, such as npm or pypi. |
| `results.registry_types[].count` | Number of servers distributed through the specified package repository. |
| `results.top_namespaces[].namespace` | Domain identifier for the developer or organization namespace. |
| `results.top_namespaces[].count` | Number of servers associated with the specified namespace. |
| `results.transports[].name` | Name of the supported communication transport protocol. |
| `results.transports[].count` | Number of servers utilizing the specified transport protocol. |
| `results.as_of` | ISO 8601 timestamp showing when the registry metrics were calculated. |

### Notes

- Takes an empty JSON object as the request body.
- The top namespaces array is capped at the 15 largest namespaces by server count.
- Responses include license and attribution strings that must be retained during downstream use.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/registry-stats.json`](../../../catalog/models/mcp-registry/registry-stats.json) · Store page: https://www.sandbase.ai/model/mcp-registry/registry-stats
