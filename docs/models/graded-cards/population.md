# Graded Cards Multi-Grader Population Report API: pricing, parameters and code examples

`graded-cards/population` · data API · Graded Cards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/graded-cards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=graded-cards%2Fpopulation#inspect)

**Price:** variable (reference: $0.00338) · **Modes:** sync

Get graded card population counts, gem rates, and grade distributions across grading companies using a card ID.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00338**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=graded-cards%2Fpopulation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=graded-cards%2Fpopulation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "graded-cards/population", "cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('graded-cards/population', {'cardId': 'ffb8699bb7f435eff4e9761f8e29358e351d777e'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("graded-cards/population", {
  "cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e"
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
	result, err := c.Run(ctx, "graded-cards/population", sandbase.Params{
		"cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/graded-cards/population` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cardId` | string | yes | Card ID from Graded Card Population Search (cards.population_search), 40 hex characters, e.g. ffb8699bb7f435eff4e9761f8e29358e351d777e. Each variant (base, 1st edition, shadowless, refractor...) has its own ID.  |

## Details

This endpoint returns census data for a specific trading card across grading companies including PSA, BGS, and SGC. It provides overall gem rates, universal grade distributions, and company-specific breakdowns including qualified and half grades. Queries require a 40-character hexadecimal card ID representing a specific card variant.

### Use cases

- Compare gem mint rates across PSA, BGS, and SGC for a specific card variant.
- Inspect the rarity and population distribution of high-grade vintage sports or TCG cards.
- Display direct links to official grading company population reports in collection trackers.
- Track census changes by reading the last population change timestamp for each grading company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/graded-cards/population" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cardId` | string | Yes | Card ID from Graded Card Population Search (cards.population_search), 40 hex characters, e.g. ffb8699bb7f435eff4e9761f8e29358e351d777e. Each variant (base, 1st edition, shadowless, refractor...) has its own ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "byGrader": [
      {
        "gemRatePercent": 0.44,
        "gems": 490,
        "grader": "psa",
        "graderCardName": "1999 Pokemon Game Charizard-Holo Base 4",
        "graderName": "PSA",
        "grades": [
          {
            "count": 490,
            "grade": "10",
            "isGem": true
          }
        ],
        "popReportUrl": "https://www.psacard.com/pop/tcg-cards/1999/pokemon-game/57801",
        "populationChangedUtc": 1798156800,
        "qualifiedGrades": [
          {
            "count": 0,
            "grade": "9"
          }
        ],
        "qualifiedTotal": 218,
        "totalGraded": 111799
      }
    ],
    "cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e",
    "cardNumber": "4",
    "category": "tcg-cards",
    "description": "1999 Pokemon Game Charizard-Holo Base 4",
    "gemRatePercent": 0.75,
    "gems": 1044,
    "graders": [
      "psa"
    ],
    "image": "https://images.gemrate.com/i/AKBdAZ9ZMJFeOfKXBkynJDDiuLBsSAFgxyV0IWEsmnVfl6kREYI9J57OIKg4Zs6lsBL1io57omT5d42o9puOVx1fgQKR4J7E",
    "imageBack": "https://images.gemrate.com/i/di-VA8tz0wJVlBTXTa1L8sctSbeoO2lKsPWb56QxLkXE11aottJ4hMB-xRFi0lfgIwwqzoSdsKaK6dLxR4WQxN1iCuH-Qmo",
    "name": "Charizard-Holo",
    "parallel": "Base",
    "populationChangedUtc": 1798243200,
    "qualifiedGrades": [
      {
        "count": 0,
        "grade": "9"
      }
    ],
    "set": "Pokemon Game",
    "totalPopulation": 138512,
    "universalGrades": [
      {
        "count": 1,
        "grade": "Perfect",
        "percentGradedHigher": 0.001,
        "percentOfTotal": 0.001
      }
    ],
    "updatedUtc": 1798243200,
    "year": 1999
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.cardId` | The 40-character hexadecimal identifier for the card variant. |
| `data.totalPopulation` | Total count of graded copies across all tracked grading companies. |
| `data.gemRatePercent` | Percentage of total graded copies that received a gem mint grade or higher. |
| `data.universalGrades[].grade` | Standardized grade tier on a shared scale, such as Gem Mint or Pristine. |
| `data.universalGrades[].percentGradedHigher` | Share of total graded copies that received a higher universal grade. |
| `data.byGrader[].grader` | Short code identifying the grading company, such as psa, bgs, or sgc. |
| `data.byGrader[].grades[].count` | Number of copies assigned this specific grade by the grading company. |
| `data.byGrader[].qualifiedTotal` | Total count of copies assigned qualifier designations such as off-center or marked. |
| `data.byGrader[].popReportUrl` | Web address for the official population report page on the grader website. |

### Notes

- The cardId parameter requires a 40-character hexadecimal string obtained from card population searches.
- Each distinct parallel, edition, and print variation has its own unique card ID.
- Timestamps such as populationChangedUtc are represented as Unix epoch timestamps in seconds.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00338 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/graded-cards/population.json`](../../../catalog/models/graded-cards/population.json) · Store page: https://www.sandbase.ai/model/graded-cards/population
