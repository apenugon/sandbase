# China Government Procurement Notice Details API: pricing, parameters and code examples

`china-gov-procurement/tender-detail` · data API · China Government Procurement · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/china-government-procurement.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftender-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Look up Chinese government procurement notice details, including buyer information, budget amounts, and full text, using an announcement URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Ftender-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Ftender-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "china-gov-procurement/tender-detail", "url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('china-gov-procurement/tender-detail', {'url': 'http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("china-gov-procurement/tender-detail", {
  "url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm"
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
	result, err := c.Run(ctx, "china-gov-procurement/tender-detail", sandbase.Params{
		"url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/china-gov-procurement/tender-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Notice link on www.ccgp.gov.cn, such as http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm: the url on any row. A notice that does not exist returns an empty result.  |

## Details

This endpoint retrieves the complete content of a Chinese government procurement notice using its official web link. It outputs the announcement title, procuring organization, administrative region, budget amount, structured summary table, and full body text. Requests require a valid notice URL from the national procurement portal.

### Use cases

- Extract project budget figures and procuring entity names for market research.
- Ingest structured tender specifications into vendor pipeline tracking systems.
- Monitor regional bidding opportunities to identify relevant public contracts.
- Inspect full tender texts to review submission requirements and qualification criteria.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/china-gov-procurement/tender-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Notice link on www.ccgp.gov.cn, such as http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm: the url on any row. A notice that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tender_detail",
  "platform": "cn_tender",
  "results": {
    "budget_text": "￥157.000000万元（人民币）",
    "buyer_name": "上海市杨浦区投资服务发展中心",
    "is_text_short": false,
    "notice_id": "t20261224_27935851",
    "platform": "cn_tender",
    "published_at": "2026-12-23T16:11:00+00:00",
    "region": "上海市",
    "source": "ccgp",
    "summary_table": [
      {
        "name": "采购项目名称",
        "value": "上海市杨浦区投资服务发展中心2027年度物业管理服务项目"
      }
    ],
    "text": "项目概况 \n 上海市杨浦区投资服务发展中心2027年度物业管理服务项目 招标项目的潜在投标人应在 上海市政府采购网 获取招标文件，并于 2027年01月13日 10:30 （北京时间）前递交投标文件。 \n 一、项目基本情况 \n 项目编号： 310110000261117152146-10399980 \n 项目名称...",
    "title": "上海市杨浦区投资服务发展中心2027年度物业管理服务项目的公开招标公告",
    "url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261224_27935851.htm"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the procurement announcement. |
| `results.buyer_name` | Name of the procuring organization or government agency. |
| `results.budget_text` | Allocated budget or contract award amount specified in the announcement. |
| `results.region` | Administrative region or municipality associated with the procurement. |
| `results.published_at` | Timestamp indicating when the notice appeared on the portal. |
| `results.summary_table[].name` | Attribute name for an item listed in the structured summary table. |
| `results.summary_table[].value` | Attribute value for an item listed in the structured summary table. |
| `results.text` | Complete body text of the procurement announcement in Chinese. |

### Notes

- The url parameter must be a valid link pointing to a notice on www.ccgp.gov.cn.
- If the requested notice does not exist, the API returns an empty result.
- Notice content and summary attributes are provided in Chinese.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/china-gov-procurement/tender-detail.json`](../../../catalog/models/china-gov-procurement/tender-detail.json) · Store page: https://www.sandbase.ai/model/china-gov-procurement/tender-detail
