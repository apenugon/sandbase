# Zhuanzhuan Device Inspection Records API: pricing, parameters and code examples

`zhuanzhuan/qc-records` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fqc-records#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent quality check records and inspection outcomes for a specific device model using its model ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fqc-records#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fqc-records#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/qc-records", "model_id": "129387"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/qc-records', {'model_id': '129387'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/qc-records", {
  "model_id": "129387"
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
	result, err := c.Run(ctx, "zhuanzhuan/qc-records", sandbase.Params{
		"model_id": "129387",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/qc-records` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `model_id` | string | yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too.  |

## Details

Retrieve up to 40 of the latest inspection records for supported hardware models, including condition grade, pass status, testing facility, and unit photos. Provide a model identifier from product or category listings to view the inspection history. The endpoint supports phones, tablets, laptops, earphones, and smartwatches.

### Use cases

- Review recent quality control pass rates for specific phone or tablet models.
- Monitor physical condition grades and hardware configurations passing through testing facilities.
- Track inspection volumes across regional testing centers for a given hardware model.
- Inspect device photo records and outcome labels for secondhand electronics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/qc-records" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_id": "129387"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_id` | string | Yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "qc_records",
  "count": 40,
  "platform": "zhuanzhuan",
  "results": [
    {
      "center_name": "成都验机中心",
      "collected_at": "2026-12-27T08:48:07+00:00",
      "id": "1599891",
      "image_url": "https://pic2.zhuanstatic.com/zhuanzh/1b489595-f788-4e52-a570-6cb5bd5841c8.jpg",
      "is_passed": false,
      "model_id": "129387",
      "platform": "zhuanzhuan",
      "qc_code_masked": "***95",
      "rank": 1,
      "specs_label": "256G 黄色 国行 全网通",
      "status_label": "不符合质检标准"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of inspection records returned in the response. |
| `results[].id` | Unique identifier for the inspection record. |
| `results[].center_name` | Name of the inspection center or warehouse facility that evaluated the unit. |
| `results[].is_passed` | Boolean flag indicating whether the unit passed inspection. |
| `results[].status_label` | Text label describing the final inspection outcome. |
| `results[].specs_label` | Condition grade and hardware configuration string for the inspected unit. |
| `results[].image_url` | Direct URL to the photograph of the evaluated unit. |
| `results[].qc_code_masked` | Masked quality control serial code assigned to the unit. |

### Notes

- Supported categories include phones, tablets, laptops, earphones, and watches; other models return an empty result list.
- Each call returns up to 40 of the latest units with no pagination options.
- The model ID corresponds to the identifiers found in search results, item details, recycle models, or category listings.
- Supplying the limit parameter trims the output array to the requested count and does not fetch older records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/qc-records.json`](../../../catalog/models/zhuanzhuan/qc-records.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/qc-records
