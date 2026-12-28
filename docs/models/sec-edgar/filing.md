# SEC EDGAR Filing API: pricing, parameters and code examples

`sec-edgar/filing` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffiling#inspect)

**Price:** about $0.01 per call · **Modes:** sync

One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing folder with size and direct URL (primary document, exhibits, XBRL instance, full submission text).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Ffiling#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Ffiling#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/filing", "accession_number": "0001140361-26-047716"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/filing', {'accession_number': '0001140361-26-047716'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec-edgar/filing", {
  "accession_number": "0001140361-26-047716"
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
	result, err := c.Run(ctx, "sec-edgar/filing", sandbase.Params{
		"accession_number": "0001140361-26-047716",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec-edgar/filing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `accession_number` | string | yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This endpoint returns complete submission metadata and associated document links for an SEC EDGAR filing identified by its accession number. It provides filing details such as form type, acceptance timestamp, 8-K items, and primary document paths, along with a full manifest of filed files and their direct SEC URLs. Filer identification can be resolved using a CIK, stock ticker, or company name alongside the required accession number format.

### Use cases

- Retrieve direct download URLs for all raw attachments and exhibits within an individual filing folder.
- Look up official filing dates, acceptance timestamps, and primary document paths for a specific accession number.
- Check whether a submission contains XBRL or Inline XBRL structured financial data.
- Inspect reported 8-K trigger items or Form 4 transaction filings for a particular company event.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/filing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession_number": "0001140361-26-047716", "cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | Yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accession_number": "0001140361-26-047716",
  "company": {
    "cik": "0000320193",
    "name": "Apple Inc.",
    "tickers": [
      "AAPL"
    ]
  },
  "document_count": 4,
  "documents": [
    {
      "last_modified": "2026-12-10 18:30:25",
      "name": "0001140361-26-047716-index-headers.html",
      "size_bytes": null,
      "url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index-headers.html"
    }
  ],
  "filing": {
    "acceptance_datetime": "2026-12-10T23:30:25.000Z",
    "accession_number": "0001140361-26-047716",
    "act": null,
    "cik": "0000320193",
    "file_number": null,
    "filing_date": "2026-12-10",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
    "film_number": null,
    "form": "4",
    "is_inline_xbrl": false,
    "is_xbrl": false,
    "items": [],
    "primary_document": "xslF345X06/form4.xml",
    "primary_document_description": "FORM 4",
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/xslF345X06/form4.xml",
    "report_date": "2026-12-08",
    "size_bytes": 4822,
    "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
  },
  "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
  "observed_at_ms": 1797128952594,
  "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `accession_number` | The unique SEC filing identifier formatted as a 20-character string with hyphens (e.g., 0001140361-26-047716). |
| `company.cik` | The ten-digit zero-padded Central Index Key of the filing entity. |
| `company.tickers[]` | List of stock ticker symbols associated with the reporting entity. |
| `document_count` | Total count of individual document files contained in the filing submission directory. |
| `documents[].url` | Direct HTTPS URL to access and download the specific file attachment on the SEC EDGAR archive. |
| `filing.acceptance_datetime` | The exact UTC timestamp in ISO 8601 format when the SEC accepted the submission. |
| `filing.form` | The SEC form designation of the filing, such as 4, 8-K, 10-K, or 10-Q. |
| `filing.primary_document_url` | Direct HTTPS URL to the primary disclosure document in the filing folder. |
| `filing.is_inline_xbrl` | Boolean indicator showing true if the filing incorporates Inline XBRL reporting, otherwise false. |

### Notes

- The accession_number parameter must follow the standard SEC format regex ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.
- Filer lookup accepts cik (with or without leading zeros), ticker (up to 12 characters, accepting dot or hyphen separators), or name matching EDGAR typeahead.
- To search across filings by entity, date, or form type before fetching details, use [sec-edgar/filings](/apis/sec-edgar/filings) or [sec-edgar/search](/apis/sec-edgar/search).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/filing.json`](../../../catalog/models/sec-edgar/filing.json) · Store page: https://www.sandbase.ai/model/sec-edgar/filing
