# MCP Registry Space Details API: pricing, parameters and code examples

`mcp-registry/space-detail` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fspace-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata and runtime status for a specific Hugging Face Space using its space identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fspace-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fspace-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/space-detail", "space_id": "Agents-MCP-Hackathon/Graphify"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/space-detail', {'space_id': 'Agents-MCP-Hackathon/Graphify'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/space-detail", {
  "space_id": "Agents-MCP-Hackathon/Graphify"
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
	result, err := c.Run(ctx, "mcp-registry/space-detail", sandbase.Params{
		"space_id": "Agents-MCP-Hackathon/Graphify",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/space-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `space_id` | string | yes | Space identifier as owner/name, such as Agents-MCP-Hackathon/Graphify, or its huggingface.co link.  |

## Details

This endpoint returns technical specifications, runtime hardware, tags, and license metadata for a designated Hugging Face Space. Querying requires either the owner and repository name string or the full Hugging Face link. The response includes status details such as the active runtime stage and community like counts.

### Use cases

- Check whether a Model Context Protocol server space is currently running.
- Inspect the runtime hardware tier and SDK configuration of a target space.
- Verify the software license and attribution requirements before integration.
- Track community popularity metrics by monitoring the like count over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/space-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"space_id": "Agents-MCP-Hackathon/Graphify"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `space_id` | string | Yes | Space identifier as owner/name, such as Agents-MCP-Hackathon/Graphify, or its huggingface.co link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "space_detail",
  "platform": "mcp_registry",
  "results": {
    "attribution": "Public MCP Spaces metadata from Hugging Face Hub API (https://huggingface.co/api/spaces). Individual Spaces carry their own repository licenses.",
    "author": "Agents-MCP-Hackathon",
    "collected_at": "2026-12-27T14:53:42+00:00",
    "created_at": "2025-06-06T08:14:06+00:00",
    "license": "HF-Public-Catalog-API",
    "like_count": 205,
    "platform": "mcp_registry",
    "runtime_hardware": "cpu-basic",
    "runtime_stage": "RUNNING",
    "sdk": "gradio",
    "source": "hf_spaces",
    "space_id": "Agents-MCP-Hackathon/Graphify",
    "space_license": "mit",
    "tags": [
      "gradio"
    ],
    "title": "Graphify",
    "updated_at": "2025-06-10T23:16:21+00:00",
    "url": "https://huggingface.co/spaces/Agents-MCP-Hackathon/Graphify"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.space_id` | Unique identifier of the space formatted as owner/name. |
| `results.title` | Display title of the space repository. |
| `results.author` | Username or organization that hosts the space. |
| `results.runtime_stage` | Current execution state of the space, such as RUNNING. |
| `results.runtime_hardware` | Hardware specification assigned to the space environment. |
| `results.sdk` | Application framework powering the space interface, such as Gradio. |
| `results.like_count` | Total number of likes accumulated by the space. |
| `results.space_license` | Repository-specific software license applied to the project. |
| `results.tags[]` | List of topic tags associated with the space. |
| `results.url` | Direct web address to the space on Hugging Face. |

### Notes

- Accepts the space identifier in the owner/name format or as a full huggingface.co web link.
- Each entry includes repository licensing and upstream attribution metadata.
- Runtime stage and hardware fields reflect the operational state of the container.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/space-detail.json`](../../../catalog/models/mcp-registry/space-detail.json) · Store page: https://www.sandbase.ai/model/mcp-registry/space-detail
