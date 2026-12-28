# China Government Procurement Notices by Category API: pricing, parameters and code examples

`china-gov-procurement/tenders` · data API · China Government Procurement · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/china-government-procurement.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftenders#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List government procurement notices across China sorted by newest first, filtered by category, province, and keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Ftenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=china-gov-procurement%2Ftenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "china-gov-procurement/tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('china-gov-procurement/tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("china-gov-procurement/tenders", {});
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
	result, err := c.Run(ctx, "china-gov-procurement/tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/china-gov-procurement/tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `scope` | string |  | Which bodies: local (default) or central government.  |
| `region` | string |  | Keep only one province, its name written in Chinese as on the notice, up to 20 characters. In tenders it filters within each page.  |
| `keyword` | string |  | Keep only notices with this word in the title or the buyer's name, in Chinese, up to 100 characters. In tenders it filters the 20 notices of each page, not the whole site: a page can hold fewer and is still charged as…  |
| `category` | string |  | Notice category: gkzb open tender, zbgg tender award, cjgg deal closed, jzxcs competitive consultation, jzxtpgg competitive negotiation, dylygg single source, xjgg request for quotation, gzgg correction, fblbgg…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns Chinese government procurement notices including tender titles, buyer names, locations, and direct links. Users can filter results by procurement category, government level, province, or specific keywords in Chinese. Results return up to 20 notices per page across up to 25 pages.

### Use cases

- Track open tender announcements across specific Chinese provinces.
- Monitor contract awards and closed deals for competitive intelligence.
- Filter public procurement opportunities matching targeted keywords or buyer names.
- Collect official tender documents and links for central and local government bids.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/china-gov-procurement/tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Notice category: gkzb open tender, zbgg tender award, cjgg deal closed, jzxcs competitive consultation, jzxtpgg competitive negotiation, dylygg single source, xjgg request for quotation, gzgg correction, fblbgg termination, zgysgg prequalification, yqzbgg invited tender or qtgg other. Default gkzb. |
| `keyword` | string | No | Keep only notices with this word in the title or the buyer's name, in Chinese, up to 100 characters. In tenders it filters the 20 notices of each page, not the whole site: a page can hold fewer and is still charged as one call; with none, there is no charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `region` | string | No | Keep only one province, its name written in Chinese as on the notice, up to 20 characters. In tenders it filters within each page. |
| `scope` | string | No | Which bodies: local (default) or central government. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tenders",
  "count": 20,
  "next_page_token": "pt1.12BkG40iYLMtm1ybIQNOhDrNxwyi615GQJpBJc5gem0Bt3k3HZ_HD7ydpezaKRQOwlng_DZ0okGEYNhBQpEUP_SwATx058-NHl3TiUIuhtFnhKks2lSOQBMS5pfsaMcZCWAFRHciIbyk5_H4TuHUWy1m8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "cn_tender",
  "results": [
    {
      "buyer_name": "黄冈市政务服务和大数据管理局本级",
      "category": "gkzb",
      "notice_id": "t20261227_27952851",
      "notice_type": "公开招标",
      "platform": "cn_tender",
      "published_at": "2026-12-27T08:19:00+00:00",
      "region": "湖北",
      "scope": "local",
      "source": "ccgp",
      "title": "黄冈市政务服务和大数据管理局本级黄冈市12345政务服务便民热线智能化平台升级改造项目第二次招标公告",
      "url": "http://www.ccgp.gov.cn/cggg/dfgg/gkzb/202612/t20261227_27952851.htm"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of procurement records returned in the current page. |
| `next_page_token` | Token used to retrieve the subsequent page of results. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of notices exist. |
| `results[].buyer_name` | Name of the government entity or purchasing organization. |
| `results[].category` | Procurement classification code, such as open tender or deal closed. |
| `results[].notice_type` | Official notice classification label in Chinese. |
| `results[].published_at` | Timestamp when the tender notice appeared online, formatted in ISO 8601. |
| `results[].region` | Province name associated with the procurement notice. |
| `results[].title` | Full title of the procurement announcement. |
| `results[].url` | Direct link to the original procurement notice webpage. |

### Notes

- To view subsequent pages, pass next_page_token into page_token while leaving all other parameters identical.
- The keyword and region parameters filter within the 20 items of each page, which can yield fewer than 20 results in a response.
- Chinese characters must be used when submitting keyword or region values.
- The final page of results contains no next_page_token.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/china-gov-procurement/tenders.json`](../../../catalog/models/china-gov-procurement/tenders.json) · Store page: https://www.sandbase.ai/model/china-gov-procurement/tenders
