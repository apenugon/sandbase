# Google Sports Scores and Standings API: pricing, parameters and code examples

`google/sports` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fsports#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve sports data including schedules, standings, player rosters, and tournament brackets using Google Knowledge Graph IDs.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fsports#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fsports#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/sports", "kgmid": "/m/0jm_", "sp": "bs", "type": "league"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/sports', {'kgmid': '/m/0jm_', 'sp': 'bs', 'type': 'league'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/sports", {
  "kgmid": "/m/0jm_",
  "sp": "bs",
  "type": "league"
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
	result, err := c.Run(ctx, "google/sports", sandbase.Params{
		"kgmid": "/m/0jm_",
		"sp": "bs",
		"type": "league",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/sports` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the country to use for the Google search. It's a two-letter country code (e.g., us for the United States, uk for United Kingdom, or fr for France). Head to the [Google countries…  |
| `hl` | string |  | Parameter defines the language to use for the Google search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter or three-digit region…  |
| `sp` | string | yes | Parameter defines the sport of the selected entity type. Available options: ft - Football bs - Basketball bb - Baseball cr - Cricket af - American football ih - Ice hockey rg - Rugby  |
| `moa` | string |  | Parameter defines the earliest time of the league and team games. Games after the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z). **Parameter…  |
| `mob` | string |  | Parameter defines the latest time of the league and team games. Games before the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z). **Parameter…  |
| `mpd` | string |  | Parameter defines the middle time of the league and team games. Games before and after the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z).…  |
| `tab` | string |  | Parameter defines the tab on the page of the selected entity type. Available options: gm - League/Team - Games sn - League/Team - Standings pl - League/Team - Players br - League/Team - Brackets st - League - Stats rn…  |
| `type` | string | yes | Parameter defines the entity type. Available options: game - Game league - League team - Team  |
| `kgmid` | string | yes | Parameter defines the Google Knowledge Graph ID of the selected entity type. It can be found in Google Search API, Google Sports API, or on [Wikidata](https://www.wikidata.org) as "Freebase ID".  |
| `season_kgmid` | string |  | Parameter defines the Google Knowledge Graph ID of the specific standings season and should be used alongside the main league or team kgmid. Available seasons can be found in Google Sports API standings results or on…  |

## Details

This endpoint provides sports scores, team standings, match schedules, and player statistics from Google Sports. Queries require a Knowledge Graph ID along with the target sport, entity type, and content tab. You can filter game schedules around specific UTC timestamps and customize the region and language.

### Use cases

- Track upcoming schedules and live match outcomes for specific sports leagues.
- Display current division standings and tournament brackets on a sports dashboard.
- Inspect historical game records within a designated ISO 8601 time window.
- Look up active player rosters and team statistics for analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/sports" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kgmid": "/m/0jm_", "sp": "bs", "type": "league", "tab": "sn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kgmid` | string | Yes | Parameter defines the Google Knowledge Graph ID of the selected entity type. It can be found in Google Search API, Google Sports API, or on [Wikidata](https://www.wikidata.org) as "Freebase ID". |
| `gl` | string | No | Parameter defines the country to use for the Google search. It's a two-letter country code (e.g., us for the United States, uk for United Kingdom, or fr for France). Head to the [Google countries page](https://serpapi.com/google-countries) for a full list of supported Google countries. |
| `hl` | string | No | Parameter defines the language to use for the Google search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter or three-digit region code (e.g., en-gb for British English, or es-419 for Latin American Spanish). Head to the [Google languages page](https://serpapi.com/google-languages) for a full list of supported Google languages. |
| `mpd` | string | No | Parameter defines the middle time of the league and team games. Games before and after the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z). **Parameter cannot be used with moa and mob parameters.** |
| `moa` | string | No | Parameter defines the earliest time of the league and team games. Games after the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z). **Parameter cannot be used with mpd parameter.** **Parameter can be used with mob parameter, but should not be later.** |
| `mob` | string | No | Parameter defines the latest time of the league and team games. Games before the specified time will be returned. The format is YYYY-MM-DDTHH:mm:ssZ, an ISO 8601 time in UTC (e.g., 2026-05-29T12:30:00Z). **Parameter cannot be used with mpd parameter.** **Parameter can be used with moa parameter, but should not be earlier.** |
| `season_kgmid` | string | No | Parameter defines the Google Knowledge Graph ID of the specific standings season and should be used alongside the main league or team kgmid. Available seasons can be found in Google Sports API standings results or on [Wikidata](https://www.wikidata.org) as "Freebase ID". **Parameter can be used as a standalone kgmid parameter to fetch tabs other than standings.** |
| `sp` | string | Yes | Parameter defines the sport of the selected entity type. Available options: ft - Football bs - Basketball bb - Baseball cr - Cricket af - American football ih - Ice hockey rg - Rugby |
| `type` | string | Yes | Parameter defines the entity type. Available options: game - Game league - League team - Team |
| `tab` | string | No | Parameter defines the tab on the page of the selected entity type. Available options: gm - League/Team - Games sn - League/Team - Standings pl - League/Team - Players br - League/Team - Brackets st - League - Stats rn - League - Rankings ov - Game - Overview (American football) **Parameter is required for league and team entity type.** **Parameter is optional for game entity type and should be used only with American football sp value.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "error": "Google Sports hasn't returned any results for this search.",
  "search_information": {
    "league_results_state": "Fully empty"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:37:45 UTC",
    "google_sports_url": "https://www.google.com/search?kgmid=/m/0jm_&sourceid=chrome&ie=UTF-8&hl=en#sie=lg;/m/0jm_;3;/m/0jm_;st;fp;1;;;;-1",
    "id": "6b315af967e833665e659761",
    "json_endpoint": "https://serpapi.com/searches/YgvGHRx0A5fXizpys-trLX8eGiuqqQiAIFrLhKpOu0k/6b315af967e833665e659761.json",
    "markdown_endpoint": "https://serpapi.com/searches/YgvGHRx0A5fXizpys-trLX8eGiuqqQiAIFrLhKpOu0k/6b315af967e833665e659761.md",
    "prettify_html_file": "https://serpapi.com/searches/YgvGHRx0A5fXizpys-trLX8eGiuqqQiAIFrLhKpOu0k/6b315af967e833665e659761.prettify",
    "processed_at": "2026-12-27 18:37:45 UTC",
    "raw_html_file": "https://serpapi.com/searches/YgvGHRx0A5fXizpys-trLX8eGiuqqQiAIFrLhKpOu0k/6b315af967e833665e659761.html",
    "status": "Success",
    "total_time_taken": 0.57
  },
  "search_parameters": {
    "engine": "google_sports",
    "hl": "en",
    "kgmid": "/m/0jm_",
    "sp": "bs",
    "tab": "sn",
    "type": "league"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `error` | Message explaining why no sports data was returned for the query. |
| `search_information.league_results_state` | State of the returned results for the specified league. |
| `search_metadata.id` | Unique identifier assigned to the search query. |
| `search_metadata.status` | Processing status of the search request. |
| `search_metadata.google_sports_url` | Direct Google URL generated for the sports search. |
| `search_metadata.total_time_taken` | Total duration of query processing in seconds. |
| `search_parameters.kgmid` | Knowledge Graph ID submitted for the entity. |
| `search_parameters.sp` | Sport code applied to filter the results. |
| `search_parameters.tab` | Selected page section code, such as games or standings. |
| `search_parameters.type` | Selected entity type, such as game, league, or team. |

### Notes

- Time boundary parameters (`mpd`, `moa`, `mob`) require ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
- The `mpd` parameter cannot be combined with `moa` or `mob`.
- The `tab` parameter is required for league and team entity types.
- Queries with missing or inactive Knowledge Graph IDs return an error message indicating no results were found.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/sports.json`](../../../catalog/models/google/sports.json) · Store page: https://www.sandbase.ai/model/google/sports
