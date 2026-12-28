# Crossref Funders Get API: pricing, parameters and code examples

`crossref/funders-get` · data API · Crossref · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crossref.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crossref%2Ffunders-get#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Look up a research funding organization in the Crossref Funder Registry by numeric ID or 10.13039 DOI to retrieve its official name, aliases, country, sub-agency hierarchy, and funded work count.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Ffunders-get#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Ffunders-get#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crossref/funders-get", "funder_id": "100000002"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crossref/funders-get', {'funder_id': '100000002'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crossref/funders-get", {
  "funder_id": "100000002"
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
	result, err := c.Run(ctx, "crossref/funders-get", sandbase.Params{
		"funder_id": "100000002",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crossref/funders-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `funder_id` | string | yes | Crossref Funder Registry ID (for example 100000002, 10.13039/100000002, or https://doi.org/10.13039/100000002).  |

## Details

This API retrieves detailed metadata for a specific research organization from the Crossref Funder Registry using its identifier. It returns the organization's official title, alternate names, country, administrative hierarchy, and total publication counts. It requires a single funder identifier provided as a numeric ID, a DOI, or a DOI URL.

### Use cases

- Resolving a funder ID discovered in publication metadata to a standardized organization name and location.
- Mapping an agency's administrative structure using its list of subordinate sub-agencies and hierarchy names.
- Comparing the volume of direct grant-funded works against publications funded across all descendant branches.
- Matching informal grant acknowledgment strings against standard aliases using the alternate names list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crossref/funders-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"funder_id": "100000002"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `funder_id` | string | Yes | Crossref Funder Registry ID (for example 100000002, 10.13039/100000002, or https://doi.org/10.13039/100000002). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alt_names": [
    "US National Institutes of Health"
  ],
  "attribution": "Bibliographic metadata from Crossref (https://api.crossref.org; factual bibliographic metadata is copyright-free / CC0). Abstracts are included only when the...",
  "descendant_work_count": 909712,
  "descendants": [
    "100000025"
  ],
  "doi": "10.13039/100000002",
  "hierarchy_names": {
    "100000002": "National Institutes of Health",
    "100000016": "U.S. Department of Health and Human Services",
    "100000025": "National Institute of Mental Health",
    "100000026": "National Institute on Drug Abuse",
    "100000027": "National Institute on Alcohol Abuse and Alcoholism",
    "100000030": "Centers for Disease Control and Prevention",
    "100000038": "U.S. Food and Drug Administration",
    "100000049": "National Institute on Aging",
    "100000050": "National Heart, Lung, and Blood Institute",
    "100000051": "National Human Genome Research Institute",
    "100000052": "NIH Office of the Director",
    "100000053": "National Eye Institute",
    "100000054": "National Cancer Institute",
    "100000055": "National Institute on Deafness and Other Communication Disorders",
    "100000056": "National Institute of Nursing Research",
    "100000057": "National Institute of General Medical Sciences",
    "100000058": "Substance Abuse and Mental Health Services Administration",
    "100000060": "National Institute of Allergy and Infectious Diseases",
    "100000061": "Fogarty International Center",
    "100000062": "National Institute of Diabetes and Digestive and Kidney Diseases",
    "100000064": "National Center for Complementary and Alternative Medicine",
    "100000065": "National Institute of Neurological Disorders and Stroke",
    "100000066": "National Institute of Environmental Health Sciences",
    "100000069": "National Institute of Arthritis and Musculoskeletal and Skin Diseases",
    "100000070": "National Institute of Biomedical Imaging and Bioengineering",
    "100000071": "National Institute of Child Health and Human Development",
    "100000072": "National Institute of Dental and Craniofacial Research",
    "100000092": "U.S. National Library of Medicine",
    "100000093": "Center for Information Technology",
    "100000096": "National Center on Minority Health and Health Disparities",
    "100000097": "National Center for Research Resources",
    "100000098": "Clinical Center",
    "100000102": "Health Resources and Services Administration",
    "100000135": "NIH Blueprint for Neuroscience Research",
    "100005227": "Centers for Medicare and Medicaid Services",
    "100005234": "Office of Public Health and Science",
    "100005239": "Indian Health Service",
    "100005240": "Administration for Children and Families",
    "100005440": "Center for Scientific Review",
    "100005821": "DHHS Office of the Secretary"
  },
  "id": "100000002",
  "location": "United States",
  "name": "National Institutes of Health",
  "replaced_by": [],
  "replaces": [],
  "uri": "https://doi.org/10.13039/100000002",
  "work_count": 487111
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The primary numeric identifier assigned to the organization in the Crossref Funder Registry. |
| `name` | The canonical name of the funding organization. |
| `doi` | The Digital Object Identifier assigned to the funder under the 10.13039 prefix. |
| `location` | The country or territory where the funding organization is located. |
| `alt_names[]` | Known aliases, previous names, acronyms, or translated variations of the funder's name. |
| `work_count` | The number of published works in Crossref directly credited to this specific funder ID. |
| `descendant_work_count` | The total number of published works credited to this funder and all of its subordinate descendant agencies. |
| `descendants[]` | Funder IDs representing sub-agencies or divisions that sit below this organization in the registry hierarchy. |
| `hierarchy_names` | A key-value map linking funder IDs to their official names for all entities in the organization's hierarchy. |

### Notes

- The `funder_id` parameter accepts a bare numeric string (such as 100000002), a DOI path (10.13039/100000002), or a full resolver URL.
- To find an organization's numeric identifier before calling this endpoint, use [crossref/funders-search](/apis/crossref/funders-search).
- The `replaces` and `replaced_by` arrays track institutional reorganizations or mergers and remain empty for organizations without historical changes.
- Data comes from Crossref and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crossref/funders-get.json`](../../../catalog/models/crossref/funders-get.json) · Store page: https://www.sandbase.ai/model/crossref/funders-get
