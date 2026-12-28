# Academic Data Citation Counts by Source API: pricing, parameters and code examples

`academic-data/citation-counts` · data API · Academic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/academic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=academic-data%2Fcitation-counts#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up citation and reference counts for an academic work across multiple scholarly indexes using its DOI.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fcitation-counts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fcitation-counts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/citation-counts", "doi": "10.1038/nature14539"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('academic-data/citation-counts', {'doi': '10.1038/nature14539'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("academic-data/citation-counts", {
  "doi": "10.1038/nature14539"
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
	result, err := c.Run(ctx, "academic-data/citation-counts", sandbase.Params{
		"doi": "10.1038/nature14539",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/academic-data/citation-counts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `doi` | string | yes | DOI of a paper, preprint or dataset, such as 10.1038/nature14539, or its doi.org link. An unknown DOI returns an empty result.  |

## Details

This endpoint returns independent citation numbers and reference totals from indexes such as Crossref, OpenCitations, DataCite, and Europe PMC side by side. It requires a valid digital object identifier (DOI) or doi.org link as input. The response provides bibliographic metrics and excludes abstracts or full-text content.

### Use cases

- Compare citation numbers for a paper across different academic databases.
- Monitor citation metrics for published datasets and preprints.
- Display external citation counts on institutional repository pages.
- Evaluate reference totals alongside citation numbers for bibliometric analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/academic-data/citation-counts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"doi": "10.1038/nature14539"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `doi` | string | Yes | DOI of a paper, preprint or dataset, such as 10.1038/nature14539, or its doi.org link. An unknown DOI returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "citation_counts",
  "platform": "academic_data",
  "results": {
    "attribution": "Aggregated citation counts from Crossref, OpenCitations (CC0), DataCite (CC0), and Europe PMC; counts are kept strictly separated by source.",
    "collected_at": "2026-12-27T14:44:24+00:00",
    "doi": "10.1038/nature14539",
    "epmc_citation_count": 19644,
    "license": "CC0-1.0 / public_metadata",
    "opencitations_citation_count": 73495,
    "opencitations_reference_count": 40,
    "platform": "academic_data",
    "source": "crossref+opencitations+datacite+europe_pmc",
    "title": "Deep learning.",
    "url": "https://doi.org/10.1038/nature14539"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The API action executed for the request. |
| `results.doi` | The Digital Object Identifier of the referenced work. |
| `results.title` | The title of the work associated with the identifier. |
| `results.url` | The canonical resolver link for the DOI. |
| `results.epmc_citation_count` | The number of citations recorded by Europe PMC. |
| `results.opencitations_citation_count` | The number of citations recorded by OpenCitations. |
| `results.opencitations_reference_count` | The number of references listed in the work according to OpenCitations. |
| `results.collected_at` | The timestamp indicating when the metrics were retrieved. |
| `results.source` | The list of indexes queried for the work. |

### Notes

- Accepts standard DOI strings or full doi.org resolver links.
- Submitting an unknown DOI returns an empty result object.
- A source field is absent if that specific index does not record the work.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/academic-data/citation-counts.json`](../../../catalog/models/academic-data/citation-counts.json) · Store page: https://www.sandbase.ai/model/academic-data/citation-counts
