# Crossref Works Get API: pricing, parameters and code examples

`crossref/works-get` · data API · Crossref · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crossref.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crossref%2Fworks-get#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Verify a DOI and retrieve its canonical Crossref bibliographic metadata, authors, journal/container, references, funding awards, license URLs, and retraction or correction signals (Crossmark and Retraction Watch).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Fworks-get#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Fworks-get#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crossref/works-get", "doi": "10.1038/nature12373"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crossref/works-get', {'doi': '10.1038/nature12373'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crossref/works-get", {
  "doi": "10.1038/nature12373"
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
	result, err := c.Run(ctx, "crossref/works-get", sandbase.Params{
		"doi": "10.1038/nature12373",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crossref/works-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `doi` | string | yes | Digital Object Identifier (for example 10.1038/nature12373). Accepts a bare DOI, doi: prefix, or full https://doi.org/ URL.  |

## Details

This API retrieves normalized bibliographic metadata from Crossref for a specific Digital Object Identifier (DOI). It returns publication details, authors, citations, funding information, licensing conditions, and retraction or update flags. It requires a single DOI passed as a bare string, with a prefix, or as a full URL.

### Use cases

- Verify the publication status and check for retraction flags on a cited academic paper.
- Extract structured author, journal, and citation references for automated bibliography generation.
- Inspect license URLs to determine if a work allows text and data mining or open redistribution.
- Retrieve publication metadata and linked funding sources for institutional compliance reporting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crossref/works-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"doi": "10.1038/nature12373"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `doi` | string | Yes | Digital Object Identifier (for example 10.1038/nature12373). Accepts a bare DOI, doi: prefix, or full https://doi.org/ URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract_license": null,
  "abstract_stripped": false,
  "attribution": "Bibliographic metadata from Crossref (https://api.crossref.org; factual bibliographic metadata is copyright-free / CC0). Abstracts are included only when the...",
  "authors": [
    {
      "family": "Kucsko",
      "given": "G.",
      "sequence": "first"
    }
  ],
  "container_title": "Nature",
  "created_date": "2013-07-30",
  "deposited_date": "2023-05-18",
  "doi": "10.1038/nature12373",
  "funders": [],
  "is_open_license": false,
  "is_referenced_by_count": 1893,
  "is_retracted": false,
  "issn": [
    "0028-0836"
  ],
  "issue": "7460",
  "language": "en",
  "licenses": [
    {
      "content_version": "tdm",
      "delay_in_days": 0,
      "open_license_verified": false,
      "start_date": "2013-07-31",
      "url": "http://www.springer.com/tdm"
    }
  ],
  "page": "54-58",
  "published_date": "2013-07-31",
  "published_year": 2013,
  "publisher": "Springer Science and Business Media LLC",
  "references": [
    {
      "doi": "10.3402/nano.v3i0.11586",
      "key": "BFnature12373_CR1",
      "unstructured": "Yue, Y. & Wang, X. Nanoscale thermal probing. Nano Rev. \n                    http://dx.doi.org/10.3402/nano.v3i0.11586\n                    \n                 ..."
    }
  ],
  "references_count": 30,
  "short_container_title": "Nature",
  "title": "Nanometre-scale thermometry in a living cell",
  "type": "journal-article",
  "update_to": [],
  "updated_by": [],
  "url": "https://doi.org/10.1038/nature12373",
  "volume": "500"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `doi` | The canonical Digital Object Identifier of the work as a string. |
| `title` | The primary title of the published work. |
| `authors[].family` | The family or last name of a contributor. |
| `authors[].sequence` | The contributor's authorship order, such as 'first' or 'additional'. |
| `is_retracted` | A boolean indicating whether the work has been retracted according to Crossmark or Retraction Watch data. |
| `abstract_stripped` | A boolean showing whether the publisher abstract was removed due to the absence of a verified CC0 or CC BY license. |
| `references[].doi` | The DOI of an individual item cited in the work's reference list, if available. |
| `references_count` | The total number of bibliographic references cited by this work. |
| `licenses[].url` | The URL pointing to the terms or license agreement associated with the work. |
| `published_date` | The formal publication date represented as an ISO 8601 string (YYYY-MM-DD). |

### Notes

- The `doi` parameter accepts a bare identifier (such as `10.1038/nature12373`), an identifier with a `doi:` prefix, or a full `https://doi.org/` URL.
- Abstract text is omitted and `abstract_stripped` is set to true unless an active CC0 or CC BY license URL is verified for the work.
- To look up works by metadata keywords or author names instead of an exact DOI, use the [crossref/works-search](/apis/crossref/works-search) API.
- Detailed metadata for organizations listed in `funders` can be resolved using the [crossref/funders-get](/apis/crossref/funders-get) API.
- Data comes from Crossref and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crossref/works-get.json`](../../../catalog/models/crossref/works-get.json) · Store page: https://www.sandbase.ai/model/crossref/works-get
