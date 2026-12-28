# Statistics Canada Daily Releases API: pricing, parameters and code examples

`statcan/daily-releases` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/statistics-canada.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=statcan%2Fdaily-releases#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To see what Statistics Canada released most recently.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=statcan%2Fdaily-releases#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=statcan%2Fdaily-releases#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/daily-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/daily-releases', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("statcan/daily-releases", {});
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
	result, err := c.Run(ctx, "statcan/daily-releases", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/statcan/daily-releases` with the body above minus `model`.

## Details

This API returns the latest daily publications from Statistics Canada's 'The Daily' bulletin. It provides the current release date, total article count, and a list of published releases containing titles, themes, summaries, and official URLs. The endpoint takes no input parameters.

### Use cases

- Tracking new statistical releases from the Canadian government in real time.
- Displaying the latest Canadian economic and demographic news headlines on an internal dashboard.
- Triggering downstream data ingestion workflows when releases under specific themes are published.
- Directing users to full Statistics Canada analytical articles via direct URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/daily-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "count": 6,
  "observed_at_ms": 1797197049362,
  "release_day": "Friday, December 11, 2026",
  "releases": [
    {
      "summary": "The net worth of Canadian households edged down in the third quarter of 2026, as liabilities outgrew assets, which were weighed down by softening real estate...",
      "theme": "Economic accounts",
      "title": "National balance sheet and financial flow accounts, third quarter 2026",
      "url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261211/dq261211a-eng.htm"
    }
  ],
  "source_url": "https://www150.statcan.gc.ca/n1/dai-quo/index-eng.htm"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `attribution` | Official copyright and licensing statement from Statistics Canada. |
| `count` | Total number of releases published on the reported release day. |
| `observed_at_ms` | Unix timestamp in milliseconds when the release data was recorded. |
| `release_day` | The publication date of the releases, formatted as a human-readable string. |
| `releases[].title` | Headline title of the individual release. |
| `releases[].theme` | Subject classification or industry sector for the release. |
| `releases[].summary` | One-paragraph text overview highlighting key findings of the release. |
| `releases[].url` | Direct URL to the full HTML article on the Statistics Canada website. |
| `source_url` | Web address of the Statistics Canada Daily index page where the content was published. |

### Notes

- No request parameters are accepted; the endpoint always returns the single most recent release day.
- All release links point directly to official bilingual Statistics Canada HTML articles.
- To look up newly updated numerical data tables rather than narrative releases, use [statcan/changed-tables](/apis/statcan/changed-tables).
- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/daily-releases.json`](../../../catalog/models/statcan/daily-releases.json) · Store page: https://www.sandbase.ai/model/statcan/daily-releases
