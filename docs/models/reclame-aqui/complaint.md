# Reclame Aqui Complaint API: pricing, parameters and code examples

`reclame-aqui/complaint` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reclame-aqui.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fcomplaint#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read one complaint's text, the company reply and the consumer's evaluation.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reclame-aqui%2Fcomplaint#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reclame-aqui%2Fcomplaint#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/complaint", "company_shortname": "magazine-luiza-loja-online", "complaint_id": "vsmgTXfXsbIl9vqB"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/complaint', {'company_shortname': 'magazine-luiza-loja-online', 'complaint_id': 'vsmgTXfXsbIl9vqB'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reclame-aqui/complaint", {
  "company_shortname": "magazine-luiza-loja-online",
  "complaint_id": "vsmgTXfXsbIl9vqB"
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
	result, err := c.Run(ctx, "reclame-aqui/complaint", sandbase.Params{
		"company_shortname": "magazine-luiza-loja-online",
		"complaint_id": "vsmgTXfXsbIl9vqB",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/reclame-aqui/complaint` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required.  |
| `complaint_id` | string |  | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$.  |
| `company_shortname` | string |  | Company shortname.  |

## Details

This API retrieves the full details of a single public Reclame Aqui complaint, including original post text, resolution status, consumer satisfaction scores, and the complete public exchange history. Requests accept either the direct complaint page URL or a combination of the company shortname and 16-character complaint ID.

### Use cases

- Reviewing the complete interaction thread between a company and an individual consumer.
- Measuring customer satisfaction outcomes based on final consumer ratings and resolution flags.
- Analyzing specific root causes and consumer narratives for reported product or service failures.
- Fetching full complaint text and metadata using IDs discovered via search or company complaint lists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/complaint" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_shortname": "magazine-luiza-loja-online", "complaint_id": "vsmgTXfXsbIl9vqB"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_shortname` | string | No | Company shortname. |
| `complaint_id` | string | No | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$. |
| `url` | string | No | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "company": {
    "id": "29266",
    "name": "Magazine Luiza - Loja Online",
    "reputation": "GREAT",
    "score": 8.2,
    "shortname": "magazine-luiza-loja-online",
    "url": "https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/"
  },
  "country": "BR",
  "created": "2026-09-20T19:55:34.000Z",
  "deal_again": true,
  "description": "Cancelamento de compra! Recebi o produto dia 02/09 solicitei cancelamento pois nãos gostei dia 08:09 até hoje não houve o cancelamento o produto já foi receb...",
  "evaluated": true,
  "id": "vsmgTXfXsbIl9vqB",
  "interactions": [
    {
      "created": "2026-09-21T11:31:27",
      "id": "FiY73QGfFEyjNHbl",
      "message": "Olá, Francielia, espero que esteja tudo bem!<br /><br />Meu nome é Maria Eduarda e faço parte da equipe Magalu, fiquei responsável por te ajudar a resolver a...",
      "type": "ANSWER"
    }
  ],
  "language": "pt-BR",
  "legacy_id": 259571877,
  "observed_at_ms": 1797262648131,
  "problem_type": {
    "id": "0000000000001227",
    "name": "Não consigo cancelar"
  },
  "product_type": {
    "id": null,
    "name": "Produto"
  },
  "score": 10,
  "solved": true,
  "status": "SOLVED",
  "title": "Não cancelaram minha compra e não fizeram o reembolso",
  "url": "https://www.reclameaqui.com.br/magazine-luiza-loja-online/nao-cancelaram-minha-compra-e-nao-fizeram-o-reembolso_vsmgTXfXsbIl9vqB/",
  "user_city": "São Paulo",
  "user_state": "SP"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The title or subject line written by the consumer. |
| `description` | The full text of the original complaint posted by the consumer. |
| `status` | The complaint's current lifecycle status, such as SOLVED. |
| `score` | The consumer's final rating for the company's resolution on a scale of 0 to 10. |
| `deal_again` | Boolean flag indicating whether the consumer answered that they would do business with the company again. |
| `interactions[]` | List of public reply messages exchanged between the company and the consumer. |
| `interactions[].type` | The interaction role and stage, such as ANSWER for company responses or FINAL_ANSWER for consumer evaluations. |
| `company.reputation` | The company's aggregate reputation level on the platform at the time of retrieval. |
| `user_city` | The city where the consumer who filed the complaint resides. |

### Notes

- Requests require either a complete complaint `url` or both `company_shortname` and a 16-character `complaint_id`.
- Target identifiers can be gathered from [reclame-aqui/company-complaints](/apis/reclame-aqui/company-complaints) or [reclame-aqui/search-complaints](/apis/reclame-aqui/search-complaints).
- Requests referencing non-existent, deleted, or invalid complaint IDs return a not found error.
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/complaint.json`](../../../catalog/models/reclame-aqui/complaint.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/complaint
