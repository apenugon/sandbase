# SEC EDGAR Ownership 13D13G Status API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fownership-13d13g-status#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a publication.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fownership-13d13g-status#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Fownership-13d13g-status#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-status', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-status", {});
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
	result, err := c.Run(ctx, "sec-edgar/ownership-13d13g-status", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Business day (YYYY-MM-DD). Default: the newest published day. Files appear at about 22:00 US Eastern; weekends and federal holidays have none. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This endpoint returns publication metadata and filing volume statistics for SEC EDGAR daily Schedule 13D and 13G index files. It provides file hashes, publication identifiers, and counts categorized by form type and schema format (structured XML versus legacy). It accepts an optional business date parameter and defaults to the most recently published day.

### Use cases

- Verify the publication state and ETag identifier before retrieving filing lists from sec-edgar/ownership-13d13g-list.
- Check the daily breakdown between modern structured Schedule 13D/13G filings and legacy formats.
- Retrieve the list of available index dates for the current calendar quarter.
- Confirm whether the daily index for a specific date has finished processing and published.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Business day (YYYY-MM-DD). Default: the newest published day. Files appear at about 22:00 US Eastern; weekends and federal holidays have none. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_dates_in_quarter": [
    "2026-10-01"
  ],
  "by_form": {
    "SCHEDULE 13D": 3,
    "SCHEDULE 13D/A": 18,
    "SCHEDULE 13G": 6,
    "SCHEDULE 13G/A": 8
  },
  "content_hash": "5cd9b86ee474361db8a971c2ffe75c51ae300266f606370d30d359771f374018",
  "date": "2026-12-11",
  "directory_last_modified_et": "12/11/2026 10:07:17 PM",
  "etag": "dba788820904113a9f67d59b8fab5f00",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json",
  "hash_source": "sha256_of_body",
  "index_row_count": 4120,
  "latest_available_date": "2026-12-11",
  "legacy_count": 0,
  "observed_at_ms": 1797128959205,
  "publication_id": "dba788820904113a9f67d59b8fab5f00",
  "published_at": "2026-12-12T03:07:17Z",
  "quarter_listing_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.json",
  "record_count": 35,
  "row_count": 70,
  "size_bytes": 990485,
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261211.json",
  "structured_count": 35,
  "structured_since": "2024-12-18"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `date` | The target business date for the index file in YYYY-MM-DD format. |
| `publication_id` | The unique identifier of the publication release, matching the source S3 ETag. |
| `size_bytes` | The total size of the daily index file in bytes. |
| `content_hash` | The SHA-256 hexadecimal hash calculated from the index file body. |
| `record_count` | The number of distinct 13D and 13G filings recorded in the daily index. |
| `structured_count` | The count of filings submitted using the structured XML schema format. |
| `legacy_count` | The count of filings submitted under the legacy text form types. |
| `by_form` | A key-value map containing filing counts grouped by specific 13D and 13G form types. |
| `available_dates_in_quarter[]` | A list of business dates in YYYY-MM-DD format that have published indexes within the active quarter. |

### Notes

- The optional date parameter requires a valid business day formatted as YYYY-MM-DD; omitting it returns data for the newest published index.
- Daily index publications typically become available around 22:00 US Eastern and are not published on weekends or federal holidays.
- Use the returned publication_id or date to query filing items through [sec-edgar/ownership-13d13g-list](/apis/sec-edgar/ownership-13d13g-list) or track revisions with [sec-edgar/ownership-13d13g-changes](/apis/sec-edgar/ownership-13d13g-changes).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-status.json`](../../../catalog/models/sec-edgar/ownership-13d13g-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-status
