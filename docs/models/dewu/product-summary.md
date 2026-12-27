# Dewu Product Price Summary API: pricing, parameters and code examples

`dewu/product-summary` · data API · Dewu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dewu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dewu%2Fproduct-summary#inspect)

**Price:** from $0.008334 per run, depending on parameters · **Modes:** sync

Look up overall product price summaries for items on Dewu using an SPU identifier, product URL, or share link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dewu/product-summary", "url": "1361813"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dewu/product-summary', {'url': '1361813'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("dewu/product-summary", {
  "url": "1361813"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "dewu/product-summary", sandbase.Params{
	"url": "1361813",
})
```

Same call via the path form: `POST /v1/api/dewu/product-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | For product_summary, provide one positive numeric Dewu SPU, a supported Dewu product URL, or one dw4.co share link that safely resolves to a unique SPU. The result is a product-level summary and does not promise…  |

## Details

This endpoint returns high-level price summaries for items listed on Dewu. Queries require a single numeric SPU identifier, a full Dewu item link, or an official dw4.co share link. The output provides product-level pricing benchmarks rather than size-specific stock levels or individual SKU quotes.

### Use cases

- Track baseline resale pricing across popular sneaker and streetwear collections.
- Monitor broad item valuation changes over time for market research.
- Verify product listing prices from shared links within social commerce monitoring tools.
- Compare Dewu price thresholds against other regional secondary goods marketplaces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dewu/product-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1361813"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | For product_summary, provide one positive numeric Dewu SPU, a supported Dewu product URL, or one dw4.co share link that safely resolves to a unique SPU. The result is a product-level summary and does not promise per-size price, stock, or buyability. |

### Notes

- The input accepts a positive numeric SPU identifier, a supported Dewu item page URL, or a single dw4.co share link.
- Resolving dw4.co links requires the destination to point to a single unique product SPU.
- Returned results provide aggregate product summaries and omit size-specific quotes, active inventory counts, and buyer availability.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dewu/product-summary.json`](../../../catalog/models/dewu/product-summary.json) · Store page: https://www.sandbase.ai/model/dewu/product-summary
