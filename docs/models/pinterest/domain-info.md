# Pinterest Website Domain Details API: pricing, parameters and code examples

`pinterest/domain-info` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fdomain-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up Pinterest platform metadata, internal identifiers, and associated pin thumbnails for a target website domain.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fdomain-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fdomain-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/domain-info", "domain": "etsy.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/domain-info', {'domain': 'etsy.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/domain-info", {
  "domain": "etsy.com"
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
	result, err := c.Run(ctx, "pinterest/domain-info", sandbase.Params{
		"domain": "etsy.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/domain-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string | yes | A website domain such as etsy.com, or a full URL on that site (the host name is used, without www.). A domain Pinterest has not recorded returns an empty result.  |

## Details

Retrieve Pinterest domain records, platform IDs, and sample pin thumbnails for any target website. The endpoint accepts a domain name or a full URL. If Pinterest has no record for the requested site, it returns empty results.

### Use cases

- Verify whether a specific merchant or brand domain is indexed on Pinterest.
- Retrieve representative pin image thumbnails associated with a website domain.
- Obtain Pinterest's internal platform identifier for a target web property.
- Check domain favicon assets and record timestamps for external link monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/domain-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "etsy.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | A website domain such as etsy.com, or a full URL on that site (the host name is used, without www.). A domain Pinterest has not recorded returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "domain_info",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:15:38+00:00",
    "domain": "etsy.com",
    "favicon_url": "https://www.google.com/s2/favicons?domain=etsy.com",
    "id": "631841297568654660",
    "platform": "pinterest",
    "thumbnail_urls": [
      "https://i.pinimg.com/originals/ec/13/43/ec1343b63ea2f175666f49de03b30390.jpg"
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The API action executed for the request. |
| `platform` | The source platform name. |
| `results.collected_at` | Timestamp indicating when the domain details were retrieved. |
| `results.domain` | The queried website domain name. |
| `results.favicon_url` | URL pointing to the domain's favicon icon. |
| `results.id` | Pinterest's unique internal identifier for the domain. |
| `results.thumbnail_urls[]` | URLs of sample pin images linked to the queried domain. |

### Notes

- Accepts a domain name or a full URL; the host name is extracted and prefixes like 'www.' are ignored.
- Domains not recorded by Pinterest yield empty results.
- The thumbnail list contains direct image links hosted on Pinterest content delivery networks.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/domain-info.json`](../../../catalog/models/pinterest/domain-info.json) · Store page: https://www.sandbase.ai/model/pinterest/domain-info
