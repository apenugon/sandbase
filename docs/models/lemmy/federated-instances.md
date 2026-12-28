# Lemmy Federated Servers API: pricing, parameters and code examples

`lemmy/federated-instances` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Ffederated-instances#inspect)

**Price:** $0.012605 per run in this example (actual price may vary) · **Modes:** sync

List the servers that a Lemmy instance links to or blocks, with filtering options for domain keywords.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Ffederated-instances#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Ffederated-instances#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/federated-instances"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/federated-instances', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/federated-instances", {});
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
	result, err := c.Run(ctx, "lemmy/federated-instances", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/federated-instances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Part of a server's domain, such as mastodon; leave it out for all.  |
| `section` | string |  | Which list: linked (default, servers it exchanges posts with) or blocked.  |
| `instance` | string |  | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too.  |

## Details

This endpoint returns federated servers associated with a chosen Lemmy instance, detailing their connection status, software type, and release version. It accepts filters for linked or blocked domains and can narrow results using a domain keyword. Queries target lemmy.zip by default.

### Use cases

- Audit the domain blocklist of a Lemmy community for moderation analysis.
- Map out Fediverse network connections between Lemmy and remote instances.
- Search for specific Mastodon or Lemmy domains federated with a target server.
- Track the software types and versions running across linked Fediverse instances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/federated-instances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too. |
| `keyword` | string | No | Part of a server's domain, such as mastodon; leave it out for all. |
| `section` | string | No | Which list: linked (default, servers it exchanges posts with) or blocked. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "federated_instances",
  "count": 300,
  "platform": "lemmy",
  "results": [
    {
      "created_at": "2025-06-11T13:06:43+00:00",
      "domain": "bandwagon.fm",
      "id": "6875",
      "instance": "lemmy.zip",
      "platform": "lemmy",
      "rank": 1,
      "section": "linked",
      "software": "emissary",
      "updated_at": "2026-12-27T00:03:09+00:00",
      "version": "0.9.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of server records returned in the response. |
| `results[].id` | Unique identifier assigned to the federation record. |
| `results[].domain` | Domain name of the federated server. |
| `results[].instance` | Host server providing the federation list. |
| `results[].rank` | Position index of the domain in the result list. |
| `results[].section` | Federation category indicating whether the server is linked or blocked. |
| `results[].software` | Application running on the remote domain, such as Mastodon or Emissary. |
| `results[].version` | Software release version reported by the remote domain. |
| `results[].created_at` | Timestamp marking when the federation record was first logged. |

### Notes

- Each call returns up to 300 servers.
- The section parameter accepts either linked or blocked.
- Leaving the keyword parameter blank returns all domains in the selected section.
- Certain servers like lemmy.world block direct querying, so queries default to lemmy.zip.

### Pricing

$0.012605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/federated-instances.json`](../../../catalog/models/lemmy/federated-instances.json) · Store page: https://www.sandbase.ai/model/lemmy/federated-instances
