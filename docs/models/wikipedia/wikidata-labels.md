# Wikipedia Wikidata Labels API: pricing, parameters and code examples

`wikipedia/wikidata-labels` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Fwikidata-labels#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Get the name of a Wikidata item or property in every language, keyed by language code.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fwikidata-labels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fwikidata-labels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/wikidata-labels", "identifier": "Q42"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/wikidata-labels', {'identifier': 'Q42'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/wikidata-labels", {
  "identifier": "Q42"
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
	result, err := c.Run(ctx, "wikipedia/wikidata-labels", sandbase.Params{
		"identifier": "Q42",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/wikidata-labels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fields` | array |  | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record.  |
| `identifier` | string | yes | Wikidata item or property ID, for example `Q42` or `P31`.  |

## Details

The Wikipedia Wikidata Labels API returns localized names for a specified Wikidata entity or property across all available Wikimedia languages. It takes a Wikidata identifier, such as an item ID (Q-number) or a property ID (P-number), along with optional field filters. The response is a single JSON object mapping language codes to their corresponding label strings.

### Use cases

- Translate entity and property IDs into human-readable titles across multiple languages for multilingual user interfaces.
- Resolve property and value identifiers into localized labels when rendering Wikidata claim statements.
- Build autocomplete search indexes that match localized entity titles against underlying Wikidata IDs.
- Retrieve lightweight naming data for a known item without fetching full entity statements and claims.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/wikidata-labels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "Q42"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Wikidata item or property ID, for example `Q42` or `P31`. |
| `fields` | array<string> | No | Return only these fields, in dot notation, for example `entity.labels.en` or `entity.statements.P569`. Omit for the full record. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ar": "دوغلاس آدمز",
  "ary": "دوڭلاس أدامز",
  "arz": "دوجلاس ادامز",
  "as": "ড’গলাছ এডাম্‌ছ",
  "az": "Duqlas Adams",
  "azb": "داقلاس آدامز",
  "ba": "Дуглас Адамс",
  "be": "Дуглас Адамс",
  "be-tarask": "Дуглас Адамз",
  "bg": "Дъглас Адамс",
  "bho": "डगलस एडम्स",
  "bn": "ডগলাস অ্যাডামস",
  "ckb": "دەگلاس ئادمز",
  "cv": "Дуглас Адамс",
  "el": "Ντάγκλας Άνταμς",
  "fa": "داگلاس آدامز",
  "gu": "ડગ્લાસ એડમ્સ",
  "he": "דאגלס אדמס",
  "hi": "डग्लस अ‍डम्स",
  "hy": "Դուգլաս Ադամս",
  "isv-cyrl": "Дуглас Адамс",
  "iu": "ᑕᒡᓚᔅ ᐋᑕᒻᔅ",
  "ja": "ダグラス・アダムズ",
  "ka": "დაგლას ადამსი",
  "kn": "ಡಗ್ಲಸ್ ಆಡಮ್ಸ್",
  "ko": "더글러스 애덤스",
  "ks": "ڈگلس ایڈمز",
  "ky": "Дуглас Адамс",
  "la": "Duglassius Adams",
  "lv": "Duglass Adamss",
  "mk": "Даглас Адамс",
  "ml": "ഡഗ്ലസ് ആഡംസ്",
  "mr": "डग्लस अॅडम्स",
  "mrj": "Адамс",
  "ms-arab": "دݢلس ايدمﺯ",
  "mul": "Douglas Adams",
  "mzn": "داگلاس آدامز",
  "nan-hani": "道哥拉斯·亞當斯",
  "nan-hant": "道哥拉斯·亞當斯",
  "ne": "डगलस एडम्स"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ar` | The label of the entity in Arabic script for standard Arabic. |
| `el` | The label of the entity in Greek characters. |
| `he` | The label of the entity in Hebrew script. |
| `ja` | The label of the entity in Japanese script. |
| `ko` | The label of the entity in Korean Hangul script. |
| `la` | The label of the entity in Latin. |
| `mul` | The international or multi-language fallback label for the entity. |
| `ru` | The label of the entity in Cyrillic script for Russian. |
| `zh` | The standard Chinese label for the entity. |
| `zh-tw` | The regional variant label of the entity for Traditional Chinese in Taiwan. |

### Notes

- The required `identifier` parameter accepts both Wikidata item identifiers (such as `Q42`) and property identifiers (such as `P31`).
- Use the optional `fields` array with dot-notation paths to filter returned language keys down to specific language codes.
- For complete item data including statements, claims, and site links instead of just labels, use the [wikipedia/wikidata-item](/apis/wikipedia/wikidata-item) endpoint.
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/wikidata-labels.json`](../../../catalog/models/wikipedia/wikidata-labels.json) · Store page: https://www.sandbase.ai/model/wikipedia/wikidata-labels
