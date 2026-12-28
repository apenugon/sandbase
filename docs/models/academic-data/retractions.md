# Academic Data Retracted Papers API: pricing, parameters and code examples

`academic-data/retractions` · data API · Academic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/academic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=academic-data%2Fretractions#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List retracted academic papers and retraction notices filtered by keyword or retraction recording dates.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fretractions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fretractions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/retractions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('academic-data/retractions', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("academic-data/retractions", {});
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
	result, err := c.Run(ctx, "academic-data/retractions", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/academic-data/retractions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search word, up to 200 characters; every retraction when left out.  |
| `end_date` | string |  | Last day the retraction was recorded, YYYY-MM-DD, included.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day the retraction was recorded, YYYY-MM-DD; not the publication date.  |

## Details

This endpoint returns bibliographic metadata for retracted papers and retraction notices, delivering 20 records per call. Filtering is available through retraction record dates and keyword search terms, while omitting parameters returns all records. The payload provides titles, DOIs, journal names, and author lists, excluding full text and abstracts.

### Use cases

- Screen citations across reference libraries to identify flagged or retracted research.
- Track the volume of journal retractions recorded within specific calendar windows.
- Look up retraction notices linked to specific research subjects or author names.
- Audit institutional bibliographies for papers marked with active retraction statuses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/academic-data/retractions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | No | Last day the retraction was recorded, YYYY-MM-DD, included. |
| `keyword` | string | No | Search word, up to 200 characters; every retraction when left out. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day the retraction was recorded, YYYY-MM-DD; not the publication date. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "retractions",
  "count": 20,
  "next_page_token": "pt1.7-wnDp4rvwQBxOW2eWCh90NvOat6u1Y_bhipeMFmnjrzjQKtORazxvd49A-sjVDqx7AOMhsRFze6BRCofeWtiVRvpxyn_oFmf0WIG85ofUD41PhRIyoIC43Qzi33OQ3yeYwyJWHVCIPDGD1UI1JOKHRgN...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "academic_data",
  "results": [
    {
      "attribution": "Metadata provided by Crossref (https://www.crossref.org); abstracts and full text excluded.",
      "author_count": 1,
      "authors": [
        "Comité Editorial y Científico de YUYAY"
      ],
      "collected_at": "2026-12-27T14:44:28+00:00",
      "container_title": "YUYAY: Estrategias, Metodologías &amp; Didácticas Educativas",
      "crossref_citation_count": 0,
      "doi": "10.59343/yuyay.retraction.126",
      "is_retracted": true,
      "issn_list": [
        "2953-6677"
      ],
      "license": "public_metadata",
      "license_urls": [
        "https://creativecommons.org/licenses/by-nc-nd/4.0"
      ],
      "platform": "academic_data",
      "published_at": "2026-09-29",
      "published_year": 2026,
      "publisher": "JLA Ediciones",
      "rank": 1,
      "reference_count": 4,
      "source": "crossref",
      "title": "Retraction: “The role of cyber expertise and other types of examinations in solving cybercrime cases”",
      "total_count": 82968,
      "url": "https://doi.org/10.59343/yuyay.retraction.126",
      "work_type": "journal-article"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string to pass as page_token in the next request to fetch subsequent entries. |
| `pagination.has_more` | Boolean indicator that specifies if additional pages of records are available. |
| `results[].doi` | Digital Object Identifier assigned to the paper or retraction notice. |
| `results[].title` | Title of the retracted work or formal notice. |
| `results[].authors` | Array of author names listed on the paper. |
| `results[].container_title` | Name of the journal, book, or proceeding hosting the work. |
| `results[].publisher` | Organization that issued the academic document. |
| `results[].is_retracted` | Boolean flag indicating whether the item is marked as retracted. |

### Notes

- Each page contains up to 20 records; pagination requires passing the next_page_token string into page_token on the next call.
- The start_date and end_date parameters accept YYYY-MM-DD format and filter by the date the retraction was logged, not the original print date.
- The keyword parameter accepts query terms up to 200 characters in length.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/academic-data/retractions.json`](../../../catalog/models/academic-data/retractions.json) · Store page: https://www.sandbase.ai/model/academic-data/retractions
