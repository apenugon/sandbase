# Dribbble Featured Work API: pricing, parameters and code examples

`dribbble/showcase` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fshowcase#inspect)

**Price:** $0.162 per run in this example (actual price may vary) · **Modes:** sync

List featured design shots from the Dribbble designer directory, optionally filtered by designer location.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.162 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.162)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fshowcase#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fshowcase#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/showcase"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/showcase', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/showcase", {});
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
	result, err := c.Run(ctx, "dribbble/showcase", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/showcase` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `location` | string |  | Only designers in this place: a city or country in English, such as London or India.  |

## Details

This endpoint returns featured work from Dribbble designers along with their names, locations, and listed skills. All inputs are optional, allowing queries for global featured items or specific geographic areas.

### Use cases

- Discover top visual and product designers based in a specific city or country.
- Curate portfolio inspiration feeds across diverse design disciplines.
- Aggregate designer skill sets and popular design project examples.
- Identify potential design talent for hiring based on featured portfolio pieces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/showcase" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | No | Only designers in this place: a city or country in English, such as London or India. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "showcase",
  "count": 145,
  "platform": "dribbble",
  "results": [
    {
      "author_location": "Warsaw, Poland",
      "author_name": "HALO LAB",
      "author_username": "halolab",
      "image_url": "https://cdn.dribbble.com/userupload/15069246/file/2133de4b9cdad4bc448af8ab5b042a04.png?resize=800x600&vertical=center",
      "platform": "dribbble",
      "rebound_count": 0,
      "shot_id": "24340514",
      "skills": [
        "visual identity"
      ],
      "title": "Websites Examples ✦ Halo Lab",
      "url": "https://dribbble.com/shots/24340514-Websites-Examples-Halo-Lab"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of returned items in the response. |
| `results[].author_name` | Full name or studio name of the designer. |
| `results[].author_username` | Dribbble profile handle of the designer. |
| `results[].author_location` | Geographic location listed on the designer's profile. |
| `results[].image_url` | Direct link to the preview image for the shot. |
| `results[].preview_video_url` | Direct link to the animated video preview, when present. |
| `results[].shot_id` | Unique numerical identifier for the shot. |
| `results[].skills[]` | Design skill tag listed by the designer. |
| `results[].title` | Title of the featured shot. |
| `results[].url` | Web address of the shot page on Dribbble. |

### Notes

- Pagination is not supported; all available results return in a single call.
- Requests without a location filter return around 135 to 145 results, while location filters return up to 50 results.
- The location parameter accepts city or country names in English, such as London or India.
- The limit parameter trims the output array to the specified maximum without altering billing.

### Pricing

$0.162 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/showcase.json`](../../../catalog/models/dribbble/showcase.json) · Store page: https://www.sandbase.ai/model/dribbble/showcase
