# Korean Law API: pricing, parameters and code examples

`korea-law/law` · data API · Korean Law Information Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/korean-law-information-center.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=korea-law%2Flaw#inspect)

**Price:** about $0.004 per call · **Modes:** sync

Quoting or checking what a Korean law says, now or on a past date.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.004)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Flaw#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=korea-law%2Flaw#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "korea-law/law", "articles": ["60"], "name": "근로기준법"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('korea-law/law', {'articles': ['60'], 'name': '근로기준법'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("korea-law/law", {
  "articles": [
    "60"
  ],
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
	result, err := c.Run(ctx, "korea-law/law", sandbase.Params{
		"articles": []any{"60"},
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

Same call via the path form: `POST /v1/api/korea-law/law` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | One exact version, from search or versions, e.g. law-286771-20261210, rule-2100000286714 or ordinance-2164527.  |
| `on` | string |  | Read the version in force on this day, YYYY-MM-DD, whichever version name, id or url points to. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `url` | string |  | A law.go.kr page address, e.g. https://www.law.go.kr/법령/근로기준법 or .../LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210.  |
| `name` | string |  | The full title exactly as the site writes it, e.g. 근로기준법 시행령; only spaces are ignored. A national law may also be named by its official short title, e.g. 자본시장법. Texts in force only. Keywords go to search.  |
| `page` | number |  | For long texts; whole articles, up to about 120,000 characters a page.  |
| `type` | string |  | What name is: national_law (acts, decrees, ministry rules; the default), administrative_rule (고시, 훈령, 예규, 공고) or local_ordinance (조례, 규칙). Leave out with id or url.  |
| `articles` | array |  | Only these articles, e.g. ["60", "43의2"]. An article the version does not have is an error.  |
| `supplementary_provisions` | boolean |  | true: also return the supplementary provisions (부칙) of every amendment, with transition rules. Default false.  |

## Details

This API retrieves the full text and metadata of a specific South Korean act, administrative rule, or local ordinance. Requests identify the law using its exact name, legal identifier, or official URL, with options to target specific articles or historical effective dates. The response includes structured article content, annex download links, managing government departments, and future un-enacted revisions.

### Use cases

- Look up the current enforceable wording of a specific article in a national act like the Labor Standards Act.
- Verify the historical legal text of an ordinance in effect on a specific past date for compliance or litigation.
- Retrieve downloadable HWP and PDF attachment links associated with statutory annexes.
- Check pending statutory amendments that have been promulgated but are not yet in force.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/korea-law/law" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"articles": ["60"], "name": "근로기준법"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `articles` | array<string> | No | Only these articles, e.g. ["60", "43의2"]. An article the version does not have is an error. |
| `id` | string | No | One exact version, from search or versions, e.g. law-286771-20261210, rule-2100000286714 or ordinance-2164527. |
| `name` | string | No | The full title exactly as the site writes it, e.g. 근로기준법 시행령; only spaces are ignored. A national law may also be named by its official short title, e.g. 자본시장법. Texts in force only. Keywords go to search. |
| `on` | string | No | Read the version in force on this day, YYYY-MM-DD, whichever version name, id or url points to. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `page` | number | No | For long texts; whole articles, up to about 120,000 characters a page. |
| `supplementary_provisions` | boolean | No | true: also return the supplementary provisions (부칙) of every amendment, with transition rules. Default false. |
| `type` | string | No | What name is: national_law (acts, decrees, ministry rules; the default), administrative_rule (고시, 훈령, 예규, 공고) or local_ordinance (조례, 규칙). Leave out with id or url. |
| `url` | string | No | A law.go.kr page address, e.g. https://www.law.go.kr/법령/근로기준법 or .../LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "annexes": [
    {
      "files": [
        {
          "format": "hwp",
          "url": "https://www.law.go.kr/LSW/flDownload.do?gubun=&flSeq=169784061&bylClsCd=110201"
        }
      ],
      "label": "별표",
      "title": "신체장해등급과 재해보상표(제80조 관련)"
    }
  ],
  "article_count": 133,
  "articles": [
    {
      "headings": [
        "제4장 근로시간과 휴식"
      ],
      "number": "제60조",
      "text": "제60조(연차 유급휴가) ① 사용자는 1년간 80퍼센트 이상 출근한 근로자에게 15일의 유급휴가를 주어야 한다. <개정 2012. 2. 1.>\n② 사용자는 계속하여 근로한 기간이 1년 미만인 근로자 또는 1년간 80퍼센트 미만 출근한 근로자에게 1개월 개근 시 1일의 유급휴가를 주...",
      "title": "연차 유급휴가",
      "upcoming": {
        "effective_dates": [
          "2027-06-10"
        ],
        "text": "제60조(연차 유급휴가) ① 사용자는 1년간 80퍼센트 이상 출근한 근로자에게 15일의 유급휴가를 주어야 한다. <개정 2012. 2. 1.>\n② 사용자는 계속하여 근로한 기간이 1년 미만인 근로자 또는 1년간 80퍼센트 미만 출근한 근로자에게 1개월 개근 시 1일의 유급휴가를 주..."
      }
    }
  ],
  "asked_date": null,
  "attachments": [],
  "departments": [
    "고용노동부(근로기준정책과 - 해고, 취업규칙, 기타)"
  ],
  "effective_date": "2026-12-10",
  "id": "law-286771-20261210",
  "law_id": "001872",
  "law_type": "법률",
  "next_page": null,
  "number": "21784",
  "observed_at_ms": 1798333189112,
  "page": 1,
  "page_count": 1,
  "page_url": "https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=286771&efYd=20261210&ancYnChk=0",
  "promulgation_date": "2026-06-09",
  "replaced_on": "2027-01-01",
  "revision": "일부개정",
  "short_title": null,
  "site_notice": null,
  "source": "법제처 국가법령정보센터 (Ministry of Government Legislation, Korean Law Information Center)",
  "status": "in_force",
  "supplementary_count": 31,
  "supplementary_provisions": [],
  "text_available": true,
  "title": "근로기준법",
  "type": "national_law"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique version identifier for the legal text combining type, internal sequence number, and effective date. |
| `title` | Official full title of the law, administrative rule, or local ordinance. |
| `effective_date` | Date when this version of the legal text took effect, formatted as YYYY-MM-DD. |
| `status` | Current enforceability status of the retrieved version, such as in_force. |
| `articles[].number` | Article label and number as written in Korean legislation, such as 제60조. |
| `articles[].text` | Full official Korean text content of the article, including paragraph numbers and revision history tags. |
| `articles[].upcoming.text` | Future revision text of the article that has been promulgated but has not yet reached its effective date. |
| `annexes[].files[].url` | Direct download link for an annex document, matching the format indicated in its file format field. |
| `departments[]` | Government ministries and sub-departments responsible for administering the legal text. |
| `text_available` | Boolean indicating whether raw text is provided; false indicates the rule is only distributed as downloadable files. |

### Notes

- To look up a version identifier before querying full text, use [korea-law/search](/apis/korea-law/search) or [korea-law/versions](/apis/korea-law/versions).
- Filtering by the articles array requires matching exact article numbers (e.g., '60' or '43의2'); requesting a nonexistent article triggers an error.
- Historical versions can be pinned using the on parameter with a YYYY-MM-DD date format regardless of whether id, name, or url was supplied.
- Full statutes can be very large; responses are paginated across whole articles with about 120,000 characters per page.
- Data comes from Korean Law and is returned as the source publishes it.

### Pricing

$0.004 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/korea-law/law.json`](../../../catalog/models/korea-law/law.json) · Store page: https://www.sandbase.ai/model/korea-law/law
