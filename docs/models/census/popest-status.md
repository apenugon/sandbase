# US Census Popest Status API: pricing, parameters and code examples

`census/popest-status` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-census-bureau.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=census%2Fpopest-status#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Before a collection run, to learn the current vintage and whether a PEP file changed since the last run.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=census%2Fpopest-status#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=census%2Fpopest-status#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/popest-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/popest-status', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("census/popest-status", {});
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
	result, err := c.Run(ctx, "census/popest-status", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/census/popest-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `state` | string |  | Optional 2-digit state FIPS: also HEAD that state's sub-est<YYYY>_<state>.csv and report it under files. Pattern: ^[0-9]{2}$.  |

## Details

The US Census Popest Status API checks the availability and update timestamps of Population Estimates Program (PEP) dataset files on the Census Bureau file server. It inspects directory listings and HTTP headers for the latest available vintage across county and sub-county estimate files. Requests accept an optional two-digit state FIPS code to include targeted state-level sub-county files.

### Use cases

- Check whether the Census Bureau has published a new PEP vintage before initiating ingestion pipelines.
- Compare file modification dates and publication IDs against previously stored values to detect dataset updates.
- Obtain direct URLs and file sizes for the national county and sub-county total CSV files.
- Inspect the available per-state sub-county files and their file-listing timestamps for a given vintage.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/popest-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `state` | string | No | Optional 2-digit state FIPS: also HEAD that state's sub-est<YYYY>_<state>.csv and report it under files. Pattern: ^[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "files": [
    {
      "content_hash": null,
      "file": "counties",
      "file_name": "co-est2025-alldata.csv",
      "last_modified": "2026-03-26T12:15:28Z",
      "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
      "published_at": "2026-03-26T12:15:28Z",
      "size_bytes": 2071735,
      "state": null,
      "url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv"
    }
  ],
  "observed_at_ms": 1797167747177,
  "retrieved_at": "2026-12-13T13:15:47Z",
  "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/",
  "subcounty_state_files": [
    {
      "file_name": "sub-est2025_1.csv",
      "listing_modified": "2026-05-14 08:45",
      "listing_size": "98K",
      "state": "01",
      "url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/totals/sub-est2025_1.csv"
    }
  ],
  "vintage": 2025,
  "vintage_directory": "2020-2025",
  "vintage_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/",
  "vintages_available": [
    "2020-2021"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `vintage` | The latest four-digit PEP vintage year detected in the directory tree. |
| `vintage_directory` | The directory name corresponding to the latest vintage range, formatted as 2020-YYYY. |
| `files[].file_name` | The exact name of the file checked on the server. |
| `files[].publication_id` | A unique identifier string composed of the vintage tag, file name, and ISO-8601 modification timestamp. |
| `files[].last_modified` | The ISO-8601 timestamp returned in the HTTP Last-Modified header for the file. |
| `files[].size_bytes` | The file size in bytes reported by the server header. |
| `files[].url` | The direct HTTPS download URL for the dataset file. |
| `subcounty_state_files[].state` | The two-digit state FIPS code associated with the sub-county file. |
| `vintages_available[]` | A list of past and present vintage directory names found on the server. |

### Notes

- Pass an optional two-digit FIPS code using the `state` parameter (such as `"06"` or `"36"`) to fetch HTTP metadata for that specific state's sub-county file.
- The `content_hash` field in `files[]` is null because the Census server does not provide publication hashes; use [census/popest-list](/apis/census/popest-list) to obtain calculated SHA-256 hashes.
- This endpoint issues metadata checks against upstream directory listings and HTTP HEAD requests, returning file details without transferring the complete CSV payloads.
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/popest-status.json`](../../../catalog/models/census/popest-status.json) · Store page: https://www.sandbase.ai/model/census/popest-status
