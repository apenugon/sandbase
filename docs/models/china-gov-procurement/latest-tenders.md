# China Government Procurement Latest Notices API: pricing, parameters and code examples

`china-gov-procurement/latest-tenders` · data API · China Government Procurement · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/china-government-procurement.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Flatest-tenders#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

List recent public procurement notices across multiple categories with optional keyword, region, and government scope filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Flatest-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Flatest-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "china-gov-procurement/latest-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('china-gov-procurement/latest-tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("china-gov-procurement/latest-tenders", {});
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
	result, err := c.Run(ctx, "china-gov-procurement/latest-tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/china-gov-procurement/latest-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `scope` | string |  | Which bodies: local (default) or central government.  |
| `region` | string |  | Keep only one province, its name written in Chinese as on the notice, up to 20 characters. In tenders it filters within each page.  |
| `keyword` | string |  | Keep only notices with this word in the title or the buyer's name, in Chinese, up to 100 characters. In tenders it filters the 20 notices of each page, not the whole site: a page can hold fewer and is still charged as…  |
| `categories` | string |  | 1 to 6 category codes, separated by commas: gkzb open tender, zbgg tender award, cjgg deal closed, jzxcs competitive consultation, jzxtpgg competitive negotiation, dylygg single source, xjgg request for quotation, gzgg…  |

## Details

This endpoint returns recent Chinese government procurement notices, including tender titles, buyer names, locations, and direct links. Users can query up to six procurement categories at once and narrow results by province, keyword, or administrative scope.

### Use cases

- Track new municipal construction tenders released in specific provinces.
- Monitor hospital procurement announcements for medical equipment acquisitions.
- Identify winning bidders and closed contract deals across regional agricultural departments.
- Aggregate procurement records for compliance audits and market competition analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/china-gov-procurement/latest-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `categories` | string | No | 1 to 6 category codes, separated by commas: gkzb open tender, zbgg tender award, cjgg deal closed, jzxcs competitive consultation, jzxtpgg competitive negotiation, dylygg single source, xjgg request for quotation, gzgg correction, fblbgg termination, zgysgg prequalification, yqzbgg invited tender or qtgg other. Default gkzb,zbgg,cjgg,jzxcs. |
| `keyword` | string | No | Keep only notices with this word in the title or the buyer's name, in Chinese, up to 100 characters. In tenders it filters the 20 notices of each page, not the whole site: a page can hold fewer and is still charged as one call; with none, there is no charge. |
| `region` | string | No | Keep only one province, its name written in Chinese as on the notice, up to 20 characters. In tenders it filters within each page. |
| `scope` | string | No | Which bodies: local (default) or central government. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "latest_tenders",
  "count": 40,
  "platform": "cn_tender",
  "results": [
    {
      "buyer_name": "集贤县农业农村局",
      "category": "cjgg",
      "notice_id": "t20261227_27952858",
      "notice_type": "成交",
      "platform": "cn_tender",
      "published_at": "2026-12-27T08:25:00+00:00",
      "region": "黑龙江",
      "scope": "local",
      "source": "ccgp",
      "title": "集贤县2026年粮食生产三化基地基础设施建设项目中标（成交）结果公告",
      "total_count": 80,
      "url": "http://www.ccgp.gov.cn/cggg/dfgg/cjgg/202612/t20261227_27952858.htm"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of notices returned in the response. |
| `results[].title` | The official headline of the procurement notice. |
| `results[].buyer_name` | The public entity or government organization procuring the goods or services. |
| `results[].category` | The short code representing the procurement method or notice stage. |
| `results[].notice_type` | The descriptive label of the notice type in Chinese. |
| `results[].published_at` | The timestamp indicating when the notice became available online. |
| `results[].region` | The province or administrative division associated with the notice. |
| `results[].url` | The direct web address to the original notice on the procurement portal. |

### Notes

- Pass between 1 and 6 comma-separated category codes to query multiple notice types simultaneously.
- The keyword and region parameters filter only within the latest 20 items of each category rather than the entire historical database.
- The region parameter expects the official Chinese province name, up to 20 characters.
- The scope parameter accepts either 'local' or 'central' to distinguish regional entities from central government bodies.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/china-gov-procurement/latest-tenders.json`](../../../catalog/models/china-gov-procurement/latest-tenders.json) · Store page: https://www.sandbase.ai/model/china-gov-procurement/latest-tenders
