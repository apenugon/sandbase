# Trendyol Product Questions and Answers API: pricing, parameters and code examples

`trendyol/questions` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fquestions#inspect)

**Price:** from $0.008396 per run, depending on parameters · **Modes:** sync

List customer inquiries and merchant responses for a specified Trendyol product link or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008396)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/questions", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/questions', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("trendyol/questions", {
  "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "trendyol/questions", sandbase.Params{
	"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417",
})
```

Same call via the path form: `POST /v1/api/trendyol/questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns customer questions and seller answers for a single Trendyol item, yielding 20 records per page. Each entry provides question and answer text, response time labels, merchant identifiers, and topic tags. Requests require a Trendyol product URL or numeric product ID.

### Use cases

- Analyze recurring customer inquiries to identify missing specifications in catalog listings.
- Monitor merchant response turnaround times across competing product listings.
- Identify common pre-order concerns and product fit questions across product categories.
- Extract customer topic tags to map common consumer interests and requested features.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "questions",
  "count": 20,
  "next_page_token": "pt1.s1c4Ha_zL1-Vd0GG-oQiIHjTgBBneDArc21UuCvnUV2XmrZayzJhmpJt39m5CVuhWxlLrNMLgiICtzoqfPdohwUhPV6_LM05B7VY-3L7qsUuKIylQVY49fpiPxALpFg-UeJAfHyK3i8e0qUJ_V3bSSJUo...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "answer_text": "Merhaba   Siyah renk mevcut değildir.",
      "answered_label": "8 saat içinde cevaplandı.",
      "author_name": "**** ****",
      "collected_at": "2026-12-27T08:46:14+00:00",
      "id": "227449153",
      "is_translated": false,
      "is_verified_purchase": false,
      "platform": "trendyol",
      "posted_at": "2024-05-27T20:23:18+00:00",
      "product_id": "33126417",
      "question_tags": [
        {
          "count": 92,
          "name": "Fonksiyon/Özellik",
          "tag_key": "FONKSIYONLAR_VE_OZELLIKLER"
        }
      ],
      "rank": 1,
      "shop_id": "120843",
      "shop_name": "ONUR MARKET",
      "text": "Siyah rengi var mı",
      "total_questions": 948
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].text` | The text of the question submitted by the shopper. |
| `results[].answer_text` | The text of the response provided by the merchant. |
| `results[].answered_label` | A display label indicating how quickly the merchant answered. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the question was posted. |
| `results[].shop_name` | The display name of the merchant store that answered the question. |
| `results[].is_verified_purchase` | A boolean indicating whether the author bought the product on the platform. |
| `results[].question_tags[].name` | The category topic name associated with the question. |
| `results[].total_questions` | The overall number of questions logged for this item. |
| `next_page_token` | A pagination token used to retrieve the subsequent page of questions. |

### Notes

- Supply either a full Trendyol product URL or the numeric product ID in the url parameter.
- Responses contain up to 20 questions per page.
- To retrieve subsequent pages, provide the next_page_token value into page_token while keeping the url parameter unchanged.

### Pricing

$0.008396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/questions.json`](../../../catalog/models/trendyol/questions.json) · Store page: https://www.sandbase.ai/model/trendyol/questions
