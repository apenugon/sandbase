# Companies House Disqualification API: pricing, parameters and code examples

`companies-house/disqualification` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/companies-house.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=companies-house%2Fdisqualification#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Fdisqualification#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Fdisqualification#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/disqualification", "id": "354kFTeGMQLnUTrczYjZhoqtVPw", "kind": "natural"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/disqualification', {'id': '354kFTeGMQLnUTrczYjZhoqtVPw', 'kind': 'natural'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("companies-house/disqualification", {
  "id": "354kFTeGMQLnUTrczYjZhoqtVPw",
  "kind": "natural"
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
	result, err := c.Run(ctx, "companies-house/disqualification", sandbase.Params{
		"id": "354kFTeGMQLnUTrczYjZhoqtVPw",
		"kind": "natural",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/companies-house/disqualification` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |
| `kind` | string | yes | Kind.  |

## Details

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

### When to use

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/disqualification" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "354kFTeGMQLnUTrczYjZhoqtVPw", "kind": "natural"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |
| `kind` | string | Yes | Kind. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "fields": [
    {
      "label": "Address provided by the disqualifying authority",
      "value": "4-Y Lesnoy Per, D. 4, Office 429, Moscow, Russia, 125047"
    }
  ],
  "id": "354kFTeGMQLnUTrczYjZhoqtVPw",
  "kind": "corporate",
  "name": "LLC SMITH",
  "observed_at_ms": 1789834000000,
  "records": [
    {
      "fields": [
        {
          "label": "Address provided by the disqualifying authority",
          "value": "4-Y Lesnoy Per, D. 4, Office 429, Moscow, Russia, 125047"
        }
      ],
      "title": "Sanction"
    }
  ],
  "returned": 1,
  "source_url": "https://find-and-update.company-information.service.gov.uk/disqualified-officers/corporate/354kFTeGMQLnUTrczYjZhoqtVPw",
  "state": "found"
}
```

### Notes

- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/disqualification.json`](../../../catalog/models/companies-house/disqualification.json) · Store page: https://www.sandbase.ai/model/companies-house/disqualification
