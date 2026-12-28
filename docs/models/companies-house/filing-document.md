# Companies House Filing Document API: pricing, parameters and code examples

`companies-house/filing-document` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/companies-house.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=companies-house%2Ffiling-document#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Ffiling-document#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Ffiling-document#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/filing-document", "company_number": "00445790", "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/filing-document', {'company_number': '00445790', 'transaction_id': 'MzU1NzY4MTAxM2FkaXF6a2N4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("companies-house/filing-document", {
  "company_number": "00445790",
  "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"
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
	result, err := c.Run(ctx, "companies-house/filing-document", sandbase.Params{
		"company_number": "00445790",
		"transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/companies-house/filing-document` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `download` | boolean |  | False returns the stable link without fetching; true retrieves PDF bytes as base64, up to 5 MiB.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |
| `transaction_id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |

## Details

This API retrieves a public filing document for a UK company using its company number and transaction ID. It returns a stable public URL for the filing PDF or optionally fetches and encodes the PDF content directly as base64 bytes.

### Use cases

- Generate direct, shareable links to official statutory filings such as annual accounts or confirmation statements.
- Download raw PDF document content into a data pipeline for automated text extraction and analysis.
- Archive filing documents locally up to 5 MiB without handling redirect chains manually.
- Integrate filing document links into internal company review or compliance portals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/filing-document" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790", "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `download` | boolean | No | False returns the stable link without fetching; true retrieves PDF bytes as base64, up to 5 MiB. |
| `transaction_id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bytes": null,
  "company_number": "00445790",
  "content_base64": null,
  "downloaded": false,
  "format": "pdf",
  "observed_at_ms": 1797128928845,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NzY4MTAxM2FkaXF6a2N4/document?format=pdf&download=0",
  "state": "link_only",
  "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_number` | The eight-character Companies House identifier for the entity associated with the filing. |
| `transaction_id` | The unique filing transaction identifier corresponding to the requested document. |
| `format` | The file format of the requested document, typically pdf. |
| `source_url` | The stable public URL pointing directly to the filing document on the Companies House service. |
| `state` | The current processing state of the request, such as link_only when the file is not downloaded. |
| `downloaded` | Boolean flag indicating whether the binary document content was downloaded in this request. |
| `bytes` | The size of the downloaded document in bytes, or null if download was not requested. |
| `content_base64` | The base64-encoded binary content of the PDF document, or null when download is false. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the document information was checked or fetched. |

### Notes

- The company_number parameter requires an exact eight-character string with leading zeros and prefixes preserved.
- Transaction IDs can be retrieved by looking up a company's submission history using [companies-house/filings](/apis/companies-house/filings).
- Setting download to true fetches the file as base64 but is strictly capped at a 5 MiB size limit.
- Signed URLs are not generated; the API returns the permanent public document viewer link in source_url.
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/filing-document.json`](../../../catalog/models/companies-house/filing-document.json) · Store page: https://www.sandbase.ai/model/companies-house/filing-document
