# Graded Cards Population Search API: pricing, parameters and code examples

`graded-cards/population-search` · data API · Graded Cards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/graded-cards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=graded-cards%2Fpopulation-search#inspect)

**Price:** about $0.00225 per call · **Modes:** sync

Search graded trading cards across major grading services using descriptive text to find card identifiers, overall populations, and gem mint counts.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00225**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "graded-cards/population-search", "query": "1999 Pokemon Base Charizard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('graded-cards/population-search', {'query': '1999 Pokemon Base Charizard'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("graded-cards/population-search", {
  "query": "1999 Pokemon Base Charizard"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "graded-cards/population-search", sandbase.Params{
	"query": "1999 Pokemon Base Charizard",
})
```

Same call via the path form: `POST /v1/api/graded-cards/population-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | 1-based results page of 10 cards, up to 5 pages. Each page is billed as one request. default `1`; range 1–5 |
| `query` | string | yes | Free text describing the card: year, set, player or character, card number and parallel, e.g. "2018 Topps Chrome Change Shohei Ohtani Refractor".  |

## Details

This endpoint queries graded card records using free-text search terms such as player name, set, year, and parallel. It returns matching card entries with aggregate population totals, gem mint quantities, gem rates, and unique card IDs. These card IDs can then serve as inputs for detailed grade breakdown queries.

### Use cases

- Locate specific trading card IDs by searching player names, sets, and card numbers.
- Compare total graded volume and gem mint rates across different card parallels.
- Identify which grading companies have evaluated copies of a specific card.
- Retrieve preview images and card metadata for inventory cataloging tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/graded-cards/population-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "1999 Pokemon Base Charizard"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Free text describing the card: year, set, player or character, card number and parallel, e.g. "2018 Topps Chrome Change Shohei Ohtani Refractor". |
| `page` | integer | No | 1-based results page of 10 cards, up to 5 pages. Each page is billed as one request. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "hasMore": true,
    "items": [
      {
        "cardId": "ffb8699bb7f435eff4e9761f8e29358e351d777e",
        "cardNumber": "4",
        "category": "tcg-cards",
        "description": "1999 Pokemon Game Charizard-Holo Base 4",
        "gemRatePercent": 0.75,
        "gems": 1044,
        "graders": [
          "psa"
        ],
        "image": "https://images.gemrate.com/i/ipPkFoUPlcAvDbRMrmypQHiAJjqEDPxF5zNvGqtBP_nH4skmiP4V760WFi3nUDPFG8KYK5x9Z5f1RKA3DnNUK0bOHSrkxB50Cw",
        "name": "Charizard-Holo",
        "parallel": "Base",
        "set": "Pokemon Game",
        "totalPopulation": 138512,
        "year": 1999
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the search returned any matching records. |
| `data.hasMore` | Indicates if additional pages of results are available. |
| `data.items[].cardId` | Unique identifier for the card variant. |
| `data.items[].description` | Full descriptive title of the card variant including year, set, name, and number. |
| `data.items[].gemRatePercent` | Percentage of graded copies that received a gem mint grade. |
| `data.items[].gems` | Total count of copies that received a gem mint grade. |
| `data.items[].graders[]` | Grading companies included in the card's recorded population data. |
| `data.items[].totalPopulation` | Total count of submitted copies graded across all recorded grading companies. |
| `data.items[].year` | Release year of the card set. |

### Notes

- The query string accepts combinations of year, set, player or character name, card number, and parallel.
- Results paginate in increments of 10 items, with page numbers supported from 1 to 5.
- The cardId value can be passed to population detail endpoints to inspect counts for individual numeric grades.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00225 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/graded-cards/population-search.json`](../../../catalog/models/graded-cards/population-search.json) · Store page: https://www.sandbase.ai/model/graded-cards/population-search
