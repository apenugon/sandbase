# IMDb Countries of Origin API: pricing, parameters and code examples

`imdb/title-countries-of-origin` · data API · IMDb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/imdb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=imdb%2Ftitle-countries-of-origin#inspect)

**Price:** $0.007143 per call · **Modes:** sync

Get countries of origin associated with an IMDb title ID using selected language and country preferences. Use it to enrich regional catalog metadata or support origin-based analysis.

## Pricing

- **$0.007143 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=imdb%2Ftitle-countries-of-origin#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=imdb%2Ftitle-countries-of-origin#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "imdb/title-countries-of-origin", "id": "tt0111161"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('imdb/title-countries-of-origin', {'id': 'tt0111161'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("imdb/title-countries-of-origin", {
  "id": "tt0111161"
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
	result, err := c.Run(ctx, "imdb/title-countries-of-origin", sandbase.Params{
		"id": "tt0111161",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/imdb/title-countries-of-origin` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | The IMDb title identifier in tt<digits> format.  |
| `languageCountry` | string |  | Language and country preferences. one of: `en_US`, `fr_CA`, `fr_FR`, `de_DE`, `hi_IN`, `it_IT`, `pt_BR`, `es_ES`, `es_US`, `es_MX`; default `"en_US"` |

## Details

Returns the countries of origin for one IMDb title. You pass an IMDb title ID in `tt<digits>` format, and you can pick a language and country preference for the returned names.

### Use cases

- Tag each title in a streaming catalog with its production country.
- Filter a film library to titles made in a given country.
- Group titles by origin to compare regional output.
- Show country names in a viewer's language on a title page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/imdb/title-countries-of-origin" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "tt0111161"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | The IMDb title identifier in tt<digits> format. |
| `languageCountry` | string | No | Language and country preferences. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "title": {
    "countriesOfOrigin": {
      "countries": [
        {
          "__typename": "CountryOfOrigin",
          "id": "US",
          "text": "United States"
        }
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title.countriesOfOrigin.countries[]` | List of countries of origin for the title. A title with several origin countries has several entries. |
| `title.countriesOfOrigin.countries[].id` | Short country code, for example `US`. |
| `title.countriesOfOrigin.countries[].text` | Country name as a display string, for example `United States`. |
| `title.countriesOfOrigin.countries[].__typename` | Object type label. It is `CountryOfOrigin` for every entry. |

### Notes

- Find the `id` in the IMDb title URL or in other IMDb APIs. It starts with `tt` and is followed by digits, such as `tt0111161`.
- Set `languageCountry` to one of `en_US`, `fr_CA`, `fr_FR`, `de_DE`, `hi_IN`, `it_IT`, `pt_BR`, `es_ES`, `es_US` or `es_MX`. The default is `en_US`.
- For more title data, call [IMDb Details](/apis/imdb/title-details-query) or [IMDb Base Info](/apis/imdb/title-base-query).

### Pricing

$0.007143 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/imdb/title-countries-of-origin.json`](../../../catalog/models/imdb/title-countries-of-origin.json) · Store page: https://www.sandbase.ai/model/imdb/title-countries-of-origin
