# SEC EDGAR Daily Index Get API: pricing, parameters and code examples

`sec-edgar/daily-index-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fdaily-index-get#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Details of one accession seen in daily_index_list or daily_index_changes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fdaily-index-get#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fdaily-index-get#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/daily-index-get", "accession": "0001620564-26-000012"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/daily-index-get', {'accession': '0001620564-26-000012'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec-edgar/daily-index-get", {
  "accession": "0001620564-26-000012"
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
	result, err := c.Run(ctx, "sec-edgar/daily-index-get", sandbase.Params{
		"accession": "0001620564-26-000012",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec-edgar/daily-index-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | A filer CIK of the filing. Default: the accession's first ten digits.  |
| `accession` | string | yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

The SEC EDGAR Daily Index Get API retrieves comprehensive filing details and associated archive documents for a single EDGAR accession number. It requires an SEC accession number and optionally accepts a filer CIK if the filing was submitted by an external agent. The endpoint returns core filing metadata, acceptance timestamps, primary document references, and direct URLs to the archived files.

### Use cases

- Look up complete file details and download URLs for a filing discovered in the daily index feed.
- Resolve the primary XML or HTML document location for an automated regulatory filing pipeline.
- Verify the exact SEC acceptance timestamp and filing size for compliance tracking.
- Enumerate all supplementary files and index documents associated with a specific submission.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/daily-index-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession": "0001620564-26-000012", "cik": "0000001800"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | Yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | A filer CIK of the filing. Default: the accession's first ten digits. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "daily_index_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261210.json",
  "document_count": 4,
  "documents": [
    {
      "last_modified": "2026-12-10 17:20:12",
      "name": "0001620564-26-000012-index-headers.html",
      "size_bytes": null,
      "url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000012/0001620564-26-000012-index-headers.html"
    }
  ],
  "observed_at_ms": 1797239300379,
  "publication_id": "3e4bf478ceec70e9c0bfbcab803ed625c697e40891773f2f9b39a9db860af818",
  "record": {
    "acceptance_datetime": "2026-12-10T22:20:12.000Z",
    "accession": "0001620564-26-000012",
    "act": null,
    "cik": "0000001800",
    "co_filer_ciks": [],
    "company_name": "ABBOTT LABORATORIES",
    "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/1800/0001620564-26-000012.txt",
    "file_number": null,
    "filed": "2026-12-10",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000012/0001620564-26-000012-index.htm",
    "form": "4",
    "index_file_name": "edgar/data/1800/0001620564-26-000012.txt",
    "is_inline_xbrl": false,
    "is_xbrl": false,
    "items": [],
    "items_source": "submissions",
    "primary_document": "xslF345X06/form4-12102026_101208.xml",
    "primary_document_description": null,
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/1800/000162056426000012/xslF345X06/form4-12102026_101208.xml",
    "publication_id": "3e4bf478ceec70e9c0bfbcab803ed625c697e40891773f2f9b39a9db860af818",
    "report_date": "2026-12-08",
    "retrieved_at": "2026-12-14T09:08:20Z",
    "size_bytes": 8599,
    "source_record_id": "0001620564-26-000012",
    "source_url": "https://data.sec.gov/submissions/CIK0000001800.json"
  },
  "source_url": "https://data.sec.gov/submissions/CIK0000001800.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `document_count` | The total number of file attachments and index files associated with the submission. |
| `documents[].name` | The filename of an individual document in the filing archive directory. |
| `documents[].url` | The direct HTTPS URL to fetch the archived document from EDGAR. |
| `record.acceptance_datetime` | The ISO 8601 UTC timestamp when the SEC accepted the submission. |
| `record.accession` | The unique SEC filing identifier formatted as ten digits, a two-digit year, and a six-digit sequence number. |
| `record.cik` | The ten-digit Central Index Key (CIK) identifying the filing entity. |
| `record.form` | The SEC submission form type, such as 4, 8-K, or 10-K. |
| `record.primary_document_url` | The full HTTPS URL pointing directly to the primary filing document. |
| `record.size_bytes` | The total size of the submission record in bytes. |

### Notes

- The `accession` parameter must strictly match the regex pattern `^[0-9]{10}-[0-9]{2}-[0-9]{6}$`.
- If `cik` is omitted, the API defaults to using the first ten digits of the accession number, which is valid for self-filed submissions but requires an explicit CIK when submitted by a filing agent.
- Use accession numbers gathered from [sec-edgar/daily-index-list](/apis/sec-edgar/daily-index-list) or [sec-edgar/daily-index-changes](/apis/sec-edgar/daily-index-changes) to query this endpoint.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-get.json`](../../../catalog/models/sec-edgar/daily-index-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-get
