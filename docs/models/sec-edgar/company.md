# SEC EDGAR Company API: pricing, parameters and code examples

`sec-edgar/company` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fcompany#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of incorporation, fiscal year end, addresses, former names and filing counts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/company", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/company', {'cik': '320193'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec-edgar/company", {
  "cik": "320193"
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
	result, err := c.Run(ctx, "sec-edgar/company", sandbase.Params{
		"cik": "320193",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec-edgar/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |

## Details

This API resolves an SEC Central Index Key (CIK), ticker symbol, or company name to a full EDGAR filer profile. It returns identifiers, listed exchanges, Standard Industrial Classification (SIC) details, business and mailing addresses, filing statistics, and historical entity names. You can provide any one of the supported lookup parameters in the request body.

### Use cases

- Resolve a stock ticker or company name to its 10-digit CIK identifier before querying SEC filing endpoints.
- Retrieve an entity's current Standard Industrial Classification (SIC) code and industry description for peer grouping.
- Inspect past corporate name changes and their effective date ranges for historical tracking.
- Extract verified corporate headquarters addresses, state of incorporation, and IRS employer identification numbers (EIN).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_address": {
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "state_or_country_description": "CA",
    "street1": "ONE APPLE PARK WAY",
    "street2": null,
    "zip_code": "95014"
  },
  "category": "Large accelerated filer",
  "cik": "0000320193",
  "ein": "942404110",
  "entity_type": "operating",
  "exchanges": [
    "Nasdaq"
  ],
  "filing_count": 2289,
  "fiscal_year_end": "0925",
  "former_names": [
    {
      "from": "2007-01-10T05:00:00.000Z",
      "name": "APPLE INC",
      "to": "2019-08-05T04:00:00.000Z"
    }
  ],
  "investor_website": null,
  "latest_filing_date": "2026-12-10",
  "lei": null,
  "mailing_address": {
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "state_or_country_description": "CA",
    "street1": "ONE APPLE PARK WAY",
    "street2": null,
    "zip_code": "95014"
  },
  "name": "Apple Inc.",
  "observed_at_ms": 1797128946647,
  "phone": "(408) 996-1010",
  "sic": "3571",
  "sic_description": "Electronic Computers",
  "source_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000320193",
  "state_of_incorporation": "CA",
  "submissions_url": "https://data.sec.gov/submissions/CIK0000320193.json",
  "tickers": [
    "AAPL"
  ],
  "website": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cik` | The ten-digit zero-padded SEC Central Index Key identifier assigned to the filer. |
| `name` | The primary legal entity name currently registered on EDGAR. |
| `tickers[]` | Trading ticker symbols associated with the filer on public exchanges. |
| `exchanges[]` | Stock exchanges where the company's securities are listed, such as Nasdaq. |
| `sic` | The four-digit Standard Industrial Classification numerical code indicating the company's primary business activity. |
| `category` | The SEC filer category classification, such as 'Large accelerated filer'. |
| `fiscal_year_end` | The month and day the company's fiscal year ends, formatted as MMDD. |
| `former_names[].name` | A previous legal or registered name used by the entity. |
| `business_address.street1` | The primary street line for the company's physical business address. |
| `filing_count` | The total number of SEC filings submitted by this entity on record. |

### Notes

- Requests require at least one identifier (`cik`, `ticker`, or `name`); when providing `cik`, leading zeros are optional.
- The `ticker` parameter accepts standard punctuation formats, supporting both hyphenated and dotted variations like 'BRK-B' or 'BRK.B'.
- Use the resolved `cik` from this endpoint to query downstream filing history via [sec-edgar/filings](/apis/sec-edgar/filings) or [sec-edgar/filing](/apis/sec-edgar/filing).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/company.json`](../../../catalog/models/sec-edgar/company.json) · Store page: https://www.sandbase.ai/model/sec-edgar/company
