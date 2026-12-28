# GitHub MCP Server Directory API: pricing, parameters and code examples

`github/mcp-servers` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fmcp-servers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List Model Context Protocol (MCP) servers cataloged in the GitHub registry using cursor-based page tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fmcp-servers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fmcp-servers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/mcp-servers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/mcp-servers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/mcp-servers", {});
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
	result, err := c.Run(ctx, "github/mcp-servers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/mcp-servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns entries from the GitHub registry of Model Context Protocol (MCP) servers, including repository details, star counts, programming languages, and version tags. Callers can provide an optional page token to navigate through the directory. Each call outputs a batch of server records along with pagination metadata.

### Use cases

- Identify popular MCP servers ranked by star count for AI agent integrations.
- Track primary programming languages and topic tags across available MCP implementations.
- Inspect open-source licenses and version numbers across cataloged server tools.
- Compile a searchable directory of external MCP server repositories and documentation URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/mcp-servers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "mcp_servers",
  "count": 30,
  "next_page_token": "pt1.8uhGmYkq9hoFwY36aEk7dgt7OMroBhCI0fMlRO4MMYLBqLqAvaB3VNv3IJ56-ueOn-vhAw-jVeBd1AI7fOLqGkU6mgNQt_AuTeh6EA-8A4dEeZ2daZ2eYmASeldd5UIFrwAsoGwYwCBpaAUfa_JVmL5cY...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "github",
  "results": [
    {
      "description": "Convert various file formats (PDF, Word, Excel, images, audio) to Markdown.",
      "display_name": "Markitdown",
      "full_name": "microsoft/markitdown",
      "id": "888092115",
      "language": "Python",
      "license": "MIT License",
      "owner_avatar_url": "https://avatars.githubusercontent.com/u/6154722?v=4",
      "platform": "github",
      "rank": 1,
      "star_count": 204755,
      "topics": [
        "langchain"
      ],
      "updated_at": "2026-12-14T08:12:46+00:00",
      "url": "https://github.com/microsoft/markitdown",
      "version": "1.0.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].display_name` | The human-readable name of the MCP server. |
| `results[].full_name` | The owner and repository name on GitHub. |
| `results[].description` | A summary of the server's functionality. |
| `results[].star_count` | The total number of stars awarded to the repository. |
| `results[].language` | The primary programming language used in the repository. |
| `results[].license` | The software license applied to the project. |
| `results[].topics[]` | A topic tag categorized under the repository. |
| `results[].version` | The release version identifier of the MCP server. |
| `next_page_token` | The pagination token to supply in the subsequent request to retrieve the next page. |

### Notes

- Omit page_token to retrieve the first page of results.
- Pass next_page_token directly as page_token in the next call to step through records.
- The last page of results contains no next_page_token value and sets pagination.has_more to false.
- Each response page returns up to 30 server records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/mcp-servers.json`](../../../catalog/models/github/mcp-servers.json) · Store page: https://www.sandbase.ai/model/github/mcp-servers
