# Google Scholar Legal Case Details API: pricing, parameters and code examples

`google/scholar-case-law` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fscholar-case-law#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve legal case details from Google Scholar using a case identifier. The response contains court data, citations, dates, and query metadata.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fscholar-case-law#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fscholar-case-law#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/scholar-case-law", "case_id": "39377733"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/scholar-case-law', {'case_id': '39377733'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/scholar-case-law", {
  "case_id": "39377733"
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
	result, err := c.Run(ctx, "google/scholar-case-law", sandbase.Params{
		"case_id": "39377733",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/scholar-case-law` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `case_id` | string | yes | Parameter defines the ID of the case you want to scrape. You can find case law case_id in [Google Scholar API](https://serpapi.com/google-scholar-api) results. Please head to the [Google Scholar API…  |

## Details

This API retrieves case law records directly from Google Scholar. It requires a valid case identifier string obtained from Google Scholar search results. The returned data provides case information, status flags, and search metadata.

### Use cases

- Retrieve citation details and docket numbers for legal research databases.
- Verify court names and decision dates for historical legal opinions.
- Inspect query execution metadata and raw output links for legal case lookups.
- Automate the collection of case law documents using known case identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/scholar-case-law" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"case_id": "39377733"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `case_id` | string | Yes | Parameter defines the ID of the case you want to scrape. You can find case law case_id in [Google Scholar API](https://serpapi.com/google-scholar-api) results. Please head to the [Google Scholar API documentation](https://serpapi.com/google-scholar-api) to learn how to use the [as_sdt](https://serpapi.com/google-scholar-api#api-parameters-search-type-as-sdt) parameter to get case law results using [Google Scholar API](https://serpapi.com/google-scholar-api). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "error": "Google Scholar Case Law hasn't returned any results for the case_id: 39377733.",
  "search_information": {
    "case_results_state": "Fully empty"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:33:41 UTC",
    "google_scholar_case_law_url": "https://scholar.google.com/scholar_case?case=39377733",
    "id": "6b315a05346aa6221e93aa04",
    "json_endpoint": "https://serpapi.com/searches/g4vB7AtmVZnYaKazdEcL3VPRx0HbtdJUEackaPTcPAc/6b315a05346aa6221e93aa04.json",
    "markdown_endpoint": "https://serpapi.com/searches/g4vB7AtmVZnYaKazdEcL3VPRx0HbtdJUEackaPTcPAc/6b315a05346aa6221e93aa04.md",
    "processed_at": "2026-12-27 18:33:41 UTC",
    "raw_html_file": "https://serpapi.com/searches/g4vB7AtmVZnYaKazdEcL3VPRx0HbtdJUEackaPTcPAc/6b315a05346aa6221e93aa04.html",
    "status": "Success",
    "total_time_taken": 1.53
  },
  "search_parameters": {
    "case_id": "39377733",
    "engine": "google_scholar_case_law"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `error` | Error description returned when no case matches the requested identifier. |
| `search_information.case_results_state` | Indication of whether the case query returned data or was empty. |
| `search_metadata.status` | Execution status of the case law search. |
| `search_metadata.google_scholar_case_law_url` | Direct URL to the case law page on Google Scholar. |
| `search_metadata.total_time_taken` | Total time in seconds spent executing the search. |
| `search_parameters.case_id` | The case identifier submitted in the request. |
| `search_parameters.engine` | The search engine type used to process the query. |

### Notes

- Requires a valid Google Scholar case ID passed as a string.
- If the supplied ID does not match an existing case, an error message is returned with an empty result state.
- Metadata fields include direct links to the raw HTML and structured JSON outputs.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/scholar-case-law.json`](../../../catalog/models/google/scholar-case-law.json) · Store page: https://www.sandbase.ai/model/google/scholar-case-law
