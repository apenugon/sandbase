# Korean Law Versions API: pricing, parameters and code examples

`korea-law/versions` · data API · Korean Law Information Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/korean-law-information-center.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=korea-law%2Fversions#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Tracing how a Korean law changed, or getting the id of an older or upcoming version.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Fversions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Fversions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "korea-law/versions", "name": "근로기준법"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('korea-law/versions', {'name': '근로기준법'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("korea-law/versions", {
  "name": "근로기준법"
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
	result, err := c.Run(ctx, "korea-law/versions", sandbase.Params{
		"name": "근로기준법",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/korea-law/versions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | One exact version, from search or versions, e.g. law-286771-20261210, rule-2100000286714 or ordinance-2164527.  |
| `url` | string |  | A law.go.kr page address, e.g. https://www.law.go.kr/법령/근로기준법 or .../LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210.  |
| `name` | string |  | The full title exactly as the site writes it, e.g. 근로기준법 시행령; only spaces are ignored. A national law may also be named by its official short title, e.g. 자본시장법. Texts in force only. Keywords go to search.  |
| `type` | string |  | What name is: national_law (acts, decrees, ministry rules; the default), administrative_rule (고시, 훈령, 예규, 공고) or local_ordinance (조례, 규칙). Leave out with id or url.  |

## Details

This API returns the complete revision history of a Korean national law, administrative rule, or local ordinance, ordered from newest to oldest. Requests require identifying the target legislation using an exact title in the name parameter, a specific version id, or an official law.go.kr url.

### Use cases

- Track upcoming legislative amendments and their scheduled effective dates for regulatory compliance.
- Retrieve version identifiers for older statutes to audit legal obligations as they existed in the past.
- Identify the enactment number and revision category for a specific change to an ordinance or decree.
- Determine which version identifier currently corresponds to the law in force.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/korea-law/versions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "근로기준법"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | One exact version, from search or versions, e.g. law-286771-20261210, rule-2100000286714 or ordinance-2164527. |
| `name` | string | No | The full title exactly as the site writes it, e.g. 근로기준법 시행령; only spaces are ignored. A national law may also be named by its official short title, e.g. 자본시장법. Texts in force only. Keywords go to search. |
| `type` | string | No | What name is: national_law (acts, decrees, ministry rules; the default), administrative_rule (고시, 훈령, 예규, 공고) or local_ordinance (조례, 규칙). Leave out with id or url. |
| `url` | string | No | A law.go.kr page address, e.g. https://www.law.go.kr/법령/근로기준법 or .../LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 52,
  "in_force_id": "law-286771-20261210",
  "observed_at_ms": 1798333187320,
  "source": "법제처 국가법령정보센터 (Ministry of Government Legislation, Korean Law Information Center)",
  "type": "national_law",
  "versions": [
    {
      "effective_date": "2027-06-10",
      "id": "law-286771-20270610",
      "law_type": "법률",
      "number": "21784",
      "page_url": "https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=286771&efYd=20270610&ancYnChk=0",
      "promulgation_date": "2026-06-09",
      "revision": "일부개정",
      "status": "upcoming",
      "title": "근로기준법"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total count of all recorded historical, current, and upcoming versions for this legislation. |
| `in_force_id` | Identifier of the version that is currently in effect. |
| `observed_at_ms` | Unix timestamp in milliseconds when this version data was recorded. |
| `versions[].id` | Unique identifier for the specific version, used to request its full text. |
| `versions[].status` | Enforcement status of the version, such as upcoming, in force, superseded, or repealed. |
| `versions[].effective_date` | Date the version takes or took effect, formatted as YYYY-MM-DD. |
| `versions[].promulgation_date` | Official publication date of the enactment, formatted as YYYY-MM-DD. |
| `versions[].revision` | Type of legislative revision in Korean, such as partial amendment (일부개정) or revision by other law (타법개정). |
| `versions[].number` | Official decree, act, or ordinance number assigned upon promulgation. |

### Notes

- When providing a name, match the full official Korean title; spaces are ignored, but partial keyword matching is not supported.
- Set the type parameter to administrative_rule or local_ordinance if querying non-national laws by name; defaults to national_law.
- To find matching laws by keyword before requesting version history, call [korea-law/search](/apis/korea-law/search).
- To retrieve the actual article text for any version listed in the response, pass its version identifier to [korea-law/law](/apis/korea-law/law).
- Data comes from Korean Law and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/korea-law/versions.json`](../../../catalog/models/korea-law/versions.json) · Store page: https://www.sandbase.ai/model/korea-law/versions
