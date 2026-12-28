# Kalshi Sports and Leagues API: pricing, parameters and code examples

`kalshi/sport-filters` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fsport-filters#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List all sports, competitions, leagues, and available market types offered on Kalshi without requiring any input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fsport-filters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fsport-filters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/sport-filters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/sport-filters', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/sport-filters", {});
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
	result, err := c.Run(ctx, "kalshi/sport-filters", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/sport-filters` with the body above minus `model`.

## Details

This endpoint returns the catalog of sports and competitions available on Kalshi along with their supported market scopes. It organizes data by sport category, listing individual leagues and their active event scopes such as games or futures. The request requires no parameters.

### Use cases

- Populate navigation menus and filter dropdowns for sports prediction market interfaces.
- Discover which sports currently offer specific market scopes like futures or win totals.
- Map Kalshi competition identifiers against external sports data feeds.
- Track changes in supported sports and leagues over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/sport-filters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "sport_filters",
  "platform": "kalshi",
  "results": {
    "collected_at": "2026-12-27T18:14:46+00:00",
    "filters_by_sport": {
      "2028 Olympics": {
        "competitions": {
          "Baseball (M)": [
            "Futures"
          ],
          "Basketball (5x5) (M)": [
            "Futures"
          ],
          "Basketball (5x5) (W)": [
            "Futures"
          ],
          "Beach Volleyball (M)": [
            "Futures"
          ],
          "Beach Volleyball (W)": [
            "Futures"
          ],
          "Cricket (M)": [
            "Futures"
          ],
          "Events": [
            "Events"
          ],
          "Flag Football (M)": [
            "Futures"
          ],
          "Indoor Volleyball (M)": [
            "Futures"
          ],
          "Indoor Volleyball (W)": [
            "Futures"
          ],
          "Lacrosse (M)": [
            "Futures"
          ],
          "Soccer (M)": [
            "Futures"
          ],
          "Soccer (W)": [
            "Futures"
          ],
          "Softball (W)": [
            "Futures"
          ]
        },
        "scopes": [
          "Futures"
        ]
      },
      "All sports": {
        "competitions": {},
        "scopes": [
          "Games"
        ]
      },
      "Baseball": {
        "competitions": {
          "Australian Baseball League": [
            "Futures"
          ],
          "Australian Baseball League (ABL)": [
            "Games"
          ],
          "Caribbean Series": [
            "Futures"
          ],
          "College Baseball": [
            "Futures"
          ],
          "Colombian Winter League (LPB)": [
            "Games"
          ],
          "Dominican Winter League (LIDOM)": [
            "Games"
          ],
          "Mexican Pacific League": [
            "Games"
          ],
          "Pro Baseball": [
            "Futures"
          ],
          "Puerto Rican Winter League (LBPRC)": [
            "Games"
          ],
          "Series of the Americas": [
            "Futures"
          ],
          "Venezuelan Winter League (LVBP)": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Basketball": {
        "competitions": {
          "Adriatic ABA": [
            "Games"
          ],
          "Australia NBL": [
            "Games"
          ],
          "Australia NBL (W)": [
            "Games"
          ],
          "Austria BSL": [
            "Games"
          ],
          "Bosnia Division I": [
            "Games"
          ],
          "Brazil NBB": [
            "Games"
          ],
          "Bulgaria NBL": [
            "Games"
          ],
          "China CBA": [
            "Games"
          ],
          "Croatia Premijer Liga": [
            "Games"
          ],
          "Czech NBL": [
            "Games"
          ],
          "Denmark Basketligaen": [
            "Games"
          ],
          "East Asia Super League": [
            "Games"
          ],
          "England Super League": [
            "Games"
          ],
          "EuroCup": [
            "Games"
          ],
          "EuroLeague": [
            "Games"
          ],
          "Europe Adriatic League 2": [
            "Games"
          ],
          "Finland Korisliiga": [
            "Games"
          ],
          "Germany BBL": [
            "Games"
          ],
          "Germany DBBL (W)": [
            "Games"
          ],
          "Greek Basketball League": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Boxing": {
        "competitions": {
          "Boxing": [
            "Futures"
          ]
        },
        "scopes": [
          "Futures"
        ]
      },
      "Chess": {
        "competitions": {
          "Bullet Brawl": [
            "Games"
          ],
          "Chess Awards": [
            "Awards"
          ],
          "Chess Tournaments": [
            "Futures"
          ],
          "FIDE Ratings": [
            "Chess Ratings"
          ],
          "FIDE World Blitz Chess Championship": [
            "Futures"
          ],
          "FIDE World Rapid Chess Championship": [
            "Futures"
          ],
          "Titled Tuesday": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Cities": {
        "competitions": {
          "City Titles": [
            "City Titles"
          ]
        },
        "scopes": [
          "City Titles"
        ]
      },
      "Cricket": {
        "competitions": {
          "Big Bash League (M)": [
            "Games"
          ],
          "IPL": [
            "Futures"
          ],
          "ODI (M)": [
            "Games"
          ],
          "ODI (W)": [
            "Games"
          ],
          "T20 (M)": [
            "Games"
          ],
          "T20 (W)": [
            "Games"
          ],
          "T20 International (W)": [
            "Games"
          ],
          "Test Series Australia vs New Zealand": [
            "Games"
          ],
          "Test Series Boland vs Western Province": [
            "Games"
          ],
          "Test Series Knights vs Titans (SA)": [
            "Games"
          ],
          "Test Series North West Dragons vs Dolphins": [
            "Games"
          ],
          "Test Series South Africa vs England": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Darts": {
        "competitions": {
          "PDC World Championship": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Esports": {
        "competitions": {
          "CS2": [
            "Games"
          ],
          "Call of Duty": [
            "Futures"
          ],
          "Dota 2": [
            "Games"
          ],
          "League of Legends": [
            "Futures"
          ],
          "Valorant": [
            "Futures"
          ],
          "eBasketball": [
            "Games"
          ],
          "eFootball": [
            "Games"
          ],
          "eSoccer": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Football": {
        "competitions": {
          "NCAA Football": [
            "Games"
          ],
          "NCAA Football DIII": [
            "Games"
          ],
          "Pro Football": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Golf": {
        "competitions": {
          "LIV": [
            "Events"
          ],
          "OWGR Rankings": [
            "H2H Rankings"
          ],
          "PGA": [
            "Future Majors"
          ],
          "Ryder Cup": [
            "Games"
          ],
          "TGL": [
            "Games"
          ],
          "The Masters": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Hockey": {
        "competitions": {
          "AHL": [
            "Games"
          ],
          "Czech Extraliga": [
            "Games"
          ],
          "Finland Liiga": [
            "Games"
          ],
          "Germany DEL": [
            "Games"
          ],
          "KHL": [
            "Games"
          ],
          "Ligue Magnus": [
            "Games"
          ],
          "NCAA Hockey": [
            "Games"
          ],
          "Pro Hockey": [
            "Games"
          ],
          "SHL": [
            "Games"
          ],
          "Switzerland National League": [
            "Futures"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Lacrosse": {
        "competitions": {
          "College Lacrosse": [
            "Futures"
          ],
          "National Lacrosse League": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "MMA": {
        "competitions": {
          "MMA": [
            "Futures"
          ],
          "MVP MMA": [
            "Events"
          ],
          "WWE": [
            "Events"
          ]
        },
        "scopes": [
          "Futures"
        ]
      },
      "Motorsport": {
        "competitions": {
          "AMA Supercross": [
            "Futures"
          ],
          "F1": [
            "Futures"
          ],
          "NASCAR Auto Parts Series": [
            "Futures"
          ],
          "NASCAR Cup Series": [
            "Futures"
          ],
          "NASCAR Truck Series": [
            "Futures"
          ]
        },
        "scopes": [
          "Futures"
        ]
      },
      "Other": {
        "competitions": {
          "Steel Bridge National Championship": [
            "Futures"
          ],
          "Track & Field": [
            "World Records"
          ]
        },
        "scopes": [
          "Futures"
        ]
      },
      "Rugby": {
        "competitions": {
          "European Rugby Champions Cup": [
            "Futures"
          ],
          "France Top 14": [
            "Games"
          ],
          "Gallagher PREM Rugby": [
            "Games"
          ],
          "Men's Rugby World Cup": [
            "Futures"
          ],
          "United Rugby Championship": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Soccer": {
        "competitions": {
          "AFC Asian Cup": [
            "Futures"
          ],
          "AFCON": [
            "Futures"
          ],
          "Australia A League": [
            "Games"
          ],
          "Australia A League Women": [
            "Games"
          ],
          "Ballon d'Or": [
            "Awards"
          ],
          "Belgian Pro League": [
            "Games"
          ],
          "Bundesliga": [
            "Games"
          ],
          "CONCACAF Gold Cup": [
            "Futures"
          ],
          "CONCACAF Nations League": [
            "Futures"
          ],
          "Champions League": [
            "Futures"
          ],
          "Club World Cup": [
            "Host"
          ],
          "Conference League": [
            "Futures"
          ],
          "Copa America": [
            "Futures"
          ],
          "Copa del Rey": [
            "Futures"
          ],
          "DFB Pokal": [
            "Futures"
          ],
          "Danish Superliga": [
            "Futures"
          ],
          "EFL Championship": [
            "Games"
          ],
          "EFL Cup": [
            "Futures"
          ],
          "EFL League One": [
            "Games"
          ],
          "EFL League Two": [
            "Games"
          ]
        },
        "scopes": [
          "Games"
        ]
      },
      "Tennis": {
        "competitions": {
          "ATP": [
            "Futures"
          ],
          "Australian Open": [
            "Events"
          ],
          "ITF": [
            "Games"
          ],
          "Men's Grand Slams": [
            "Futures"
          ],
          "Six Kings Slam": [
            "Games"
          ],
          "WTA": [
            "WTA Rankings"
          ],
          "Women's Grand Slams": [
            "Futures"
          ]
        },
        "scopes": [
          "Games"
        ]
      }
    },
    "platform": "kalshi",
    "sports": [
      "All sports"
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation identifier for the retrieved dataset. |
| `platform` | The platform identifier for the market data. |
| `results.collected_at` | The ISO 8601 timestamp recording when the data was retrieved. |
| `results.filters_by_sport` | An object containing sports categories as keys with their respective competitions and scopes. |
| `results.filters_by_sport.Darts.competitions` | An object listing the available competitions and tournaments for the sport. |
| `results.filters_by_sport.Darts.scopes[]` | A list of market scopes available across the sport category. |

### Notes

- The request body requires an empty JSON object with no additional parameters.
- General categories such as 'All sports' return an empty competitions dictionary but list aggregate scopes.
- Market scopes indicate the event formats offered, such as Games, Futures, Events, or Win Totals.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/sport-filters.json`](../../../catalog/models/kalshi/sport-filters.json) · Store page: https://www.sandbase.ai/model/kalshi/sport-filters
