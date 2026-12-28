# Georgia Corporations Get Name History API: pricing, parameters and code examples

`georgia-sos/get-name-history` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/georgia-secretary-of-state.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=georgia-sos%2Fget-name-history#inspect)

**Price:** about $0.01 per call · **Modes:** sync

With a business_id from search_businesses, to see the entity's former names.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fget-name-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fget-name-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/get-name-history", "business_id": "567669"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/get-name-history', {'business_id': '567669'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("georgia-sos/get-name-history", {
  "business_id": "567669"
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
	result, err := c.Run(ctx, "georgia-sos/get-name-history", sandbase.Params{
		"business_id": "567669",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/georgia-sos/get-name-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `business_id` | string | yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$.  |

## Details

The Georgia Corporations Get Name History API returns the historical record of name changes for an entity registered with the Georgia Secretary of State. It accepts a single internal numeric business identifier obtained from search endpoints. The response details previous legal names, filing numbers, and relevant dates, or returns an empty list if the entity has never changed its name.

### Use cases

- Verify whether a Georgia company previously operated under a different legal entity name.
- Match legacy contracts or invoices referencing a prior business name to its current corporate entity.
- Trace entity identity during corporate due diligence and anti-money laundering investigations.
- Resolve entity naming discrepancies when cross-referencing external public records against Georgia state filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/get-name-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"business_id": "567669"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_id` | string | Yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_id": "567669",
  "name_changes": [],
  "observed_at_ms": 1797167795885,
  "source_url": "https://ecorp.sos.ga.gov/BusinessSearch/NameChangeHistory"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `business_id` | The internal numeric identifier of the Georgia business entity as a string. |
| `name_changes` | A list of past name change records for the entity, which is empty if no name changes have occurred. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the data was retrieved. |
| `source_url` | The Georgia Secretary of State portal URL where the name change history record is published. |

### Notes

- The required `business_id` is an internal numeric string of 1 to 12 digits obtained from [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses).
- Most entities have never changed their name, making an empty `name_changes` list a normal valid response rather than an error.
- An invalid or non-existent `business_id` returns a not-found status rather than an empty list, after verifying against the core entity record.
- For complete document filing records beyond name changes, query [georgia-sos/get-filing-history](/apis/georgia-sos/get-filing-history).
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-name-history.json`](../../../catalog/models/georgia-sos/get-name-history.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-name-history
