# MCP Registry Remote Servers API: pricing, parameters and code examples

`mcp-registry/remote-servers` · data API · MCP Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mcp-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fremote-servers#inspect)

**Price:** $0.006958 per run in this example (actual price may vary) · **Modes:** sync

List remote Model Context Protocol servers accessible via network endpoints, filtered by transport protocol or search terms.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fremote-servers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mcp-registry%2Fremote-servers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/remote-servers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mcp-registry/remote-servers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mcp-registry/remote-servers", {});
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
	result, err := c.Run(ctx, "mcp-registry/remote-servers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mcp-registry/remote-servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search word, such as “playwright” or “github”, up to 100 characters. In search it is matched against server names, titles and descriptions; in mcp_spaces it adds a topic. Required in search, optional elsewhere.  |
| `transport` | string |  | Protocol of the remote endpoint: streamable-http or sse. Leave it out for both.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns listings of remote Model Context Protocol (MCP) servers along with their network addresses and transport types. Users can filter entries by search terms or select protocols such as streamable-http or sse. Responses deliver up to 20 servers per call with pagination tokens.

### Use cases

- Locate active HTTP streaming endpoints for integrating cloud-hosted MCP tools.
- Filter remote tools compatible specifically with server-sent events.
- Catalog available remote services matching a particular tool category or framework.
- Verify endpoint URLs and software licenses across registered remote MCP utilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mcp-registry/remote-servers" \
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
| `transport` | string | No | Protocol of the remote endpoint: streamable-http or sse. Leave it out for both. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "remote_servers",
  "count": 20,
  "next_page_token": "pt1.4-sUOSbl5L2tS8Dzq2TukCd1T2OoWaBM6b6oC299JSccbqVCF0brpH5e_ftPG_ygsILtFJAU8odRvNH85PjbTfQLMYopKy5rKrkDXSNxV0e4cgLRqf4Bd0aRsvtw6Qk_6OzIxoLv4FyrraCEFUO1_8aJE...",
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
      "description": "Create meeting polls, compare time zones, and share voting links. No account needed to start.",
      "has_packages": false,
      "has_remotes": true,
      "homepage_url": "https://colleague.ac/polls/",
      "is_latest": true,
      "license": "Apache-2.0 / MIT",
      "name": "ac.colleague/meeting-polls",
      "namespace": "ac.colleague",
      "packages": [],
      "platform": "mcp_registry",
      "published_at": "2026-12-19T09:34:45+00:00",
      "rank": 1,
      "remotes": [
        {
          "type": "streamable-http",
          "url": "https://colleague.ac/polls/mcp"
        }
      ],
      "source": "mcp_official",
      "status": "active",
      "title": "Colleague Meeting Polls",
      "updated_at": "2026-12-19T09:34:45+00:00",
      "version": "0.2.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Unique identifier of the server within its namespace. |
| `results[].title` | Human-readable display title of the server. |
| `results[].description` | Summary explaining the features and capabilities of the server. |
| `results[].remotes[].type` | Transport protocol used to connect to the remote endpoint, such as streamable-http or sse. |
| `results[].remotes[].url` | Network address where the remote server listens for connections. |
| `results[].license` | Software license terms governing usage of the server code. |
| `results[].version` | Current release version string of the server. |
| `next_page_token` | Cursor token passed into subsequent calls to retrieve the next page of results. |

### Notes

- Each page contains up to 20 results.
- Pass the returned next_page_token value as page_token to fetch the following page with all other parameters unchanged.
- The transport parameter accepts streamable-http or sse; leaving it empty returns endpoints for both protocols.
- The keyword parameter accepts query strings up to 100 characters.

### Pricing

$0.006958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mcp-registry/remote-servers.json`](../../../catalog/models/mcp-registry/remote-servers.json) · Store page: https://www.sandbase.ai/model/mcp-registry/remote-servers
