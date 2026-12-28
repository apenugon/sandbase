# Korean Law Search API: pricing, parameters and code examples

`korea-law/search` · data API · Korean Law Information Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/korean-law-information-center.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=korea-law%2Fsearch#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Finding a Korean law's exact title or id from a keyword, or browsing laws on a topic.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "korea-law/search", "query": "근로기준법"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('korea-law/search', {'query': '근로기준법'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("korea-law/search", {
  "query": "근로기준법"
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
	result, err := c.Run(ctx, "korea-law/search", sandbase.Params{
		"query": "근로기준법",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/korea-law/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 50 results per page.  |
| `type` | string |  | national_law (default) covers act (법률), enforcement_decree (대통령령) and enforcement_rule (총리령, 부령). administrative_rule: 고시, 훈령, 예규, 공고. local_ordinance: 조례, 규칙.  |
| `query` | string | yes | Korean keywords, matched by the site itself, e.g. 개인정보 보호. Put a region in region, an id in law.  |
| `region` | string |  | Province or metropolitan city, local_ordinance only. Put a district such as 수성구 in query.  |
| `versions` | string |  | in_force (default). in_force_and_upcoming adds promulgated versions not in force yet, national laws only. past searches the site's history list, repealed laws included, by title only.  |
| `search_in` | string |  | title (default) or the full text.  |

## Details

The Korean Law Search API queries South Korean statutes, decrees, administrative rules, and municipal ordinances on law.go.kr. It accepts Korean search keywords and optional filters for law category, jurisdiction, and active status. Results return up to 50 items per page with identifiers, dates, issuing bodies, and official source links.

### Use cases

- Find the official identifier and title of a national law using Korean keywords.
- Look up local municipal ordinances by filtering for specific provinces or cities.
- Search historical or repealed legislation by setting the version filter to past records.
- Monitor newly promulgated decrees and rules that are scheduled to take effect in the future.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/korea-law/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "근로기준법"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 50 results per page. |
| `query` | string | Yes | Korean keywords, matched by the site itself, e.g. 개인정보 보호. Put a region in region, an id in law. |
| `region` | string | No | Province or metropolitan city, local_ordinance only. Put a district such as 수성구 in query. |
| `search_in` | string | No | title (default) or the full text. |
| `type` | string | No | national_law (default) covers act (법률), enforcement_decree (대통령령) and enforcement_rule (총리령, 부령). administrative_rule: 고시, 훈령, 예규, 공고. local_ordinance: 조례, 규칙. |
| `versions` | string | No | in_force (default). in_force_and_upcoming adds promulgated versions not in force yet, national laws only. past searches the site's history list, repealed laws included, by title only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "next_page": null,
  "observed_at_ms": 1798333187059,
  "page": 1,
  "query": "근로기준법",
  "results": [
    {
      "effective_date": "2026-12-10",
      "id": "law-286771-20261210",
      "issuer": "고용노동부",
      "law_type": "법률",
      "number": "21784",
      "page_url": "https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210&ancYnChk=0",
      "promulgation_date": "2026-06-09",
      "revision": "일부개정",
      "status": "in_force",
      "title": "근로기준법",
      "type": "national_law"
    }
  ],
  "source": "법제처 국가법령정보센터 (Ministry of Government Legislation, Korean Law Information Center)",
  "total_count": 3
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of law records returned in the current page. |
| `next_page` | Next page number for pagination, or null if no further pages exist. |
| `total_count` | Total count of matching law records across all pages. |
| `results[].id` | Unique law version identifier combining law sequence and effective date. |
| `results[].title` | Official Korean title of the law, decree, or ordinance. |
| `results[].law_type` | Specific statutory classification in Korean, such as act (법률) or presidential decree (대통령령). |
| `results[].number` | Official proclamation number assigned to this statutory instrument. |
| `results[].effective_date` | Date the law revision takes effect, formatted as YYYY-MM-DD. |
| `results[].promulgation_date` | Date the law was promulgated and published, formatted as YYYY-MM-DD. |
| `results[].page_url` | Direct URL to view the statute on the law.go.kr portal. |

### Notes

- Searches default to titles of in-force national laws; set `search_in` to `full text` or `versions` to `past` to search body content or repealed records.
- The `region` parameter applies only when `type` is set to `local_ordinance`, using province or metropolitan city names.
- Each page returns a maximum of 50 records, navigable via the `page` parameter.
- Once you retrieve a law's exact identifier or title, use [korea-law/law](/apis/korea-law/law) to fetch its full statutory text or [korea-law/versions](/apis/korea-law/versions) to inspect its revision history.
- Data comes from Korean Law and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/korea-law/search.json`](../../../catalog/models/korea-law/search.json) · Store page: https://www.sandbase.ai/model/korea-law/search
