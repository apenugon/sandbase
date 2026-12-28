# Google Related Questions API: pricing, parameters and code examples

`google/related-questions` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Frelated-questions#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve additional People Also Ask questions from Google search results using a continuation token.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Frelated-questions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Frelated-questions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/related-questions", "next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5ZUcxRWN6QXROVEp0ZUZWRFRWSnBNRnB6ZFhSblZGcGxSVmw2WDJSd1FSSVhNVlp2ZUdFNFptVkNkR1V5Y1hSelVISTBaamd5UVRnYUlrRklUakJGTjBWM1pGcG5hM0ZZV0d4MlJUQTBOV2t6UWxwSmRGWmxURlJaWkhjIiwiZmN2IjoiMyIsImVpIjpudWxsLCJxYyI6IkNoeG9iM2NnWkc5bGN5QmpiMlptWldVZ1lXWm1aV04wSUhOc1pXVndFQUFZQVgzdTVrMF8iLCJxdWVzdGlvbiI6IldoYXQgaXMgdGhlIDIgaG91ciBjb2ZmZWUgcnVsZT8iLCJsayI6IkdoNTNhR0YwSUdseklIUm9aU0F5SUdodmRYSWdZMjltWm1WbElISjFiR1UiLCJicyI6ImM0M1BNUXZDTUJBRllGd3pPV2ZRRzJ4RjNmSUhNamc1aVRnVXg5cGN6ZEdqcVdsSzhkOGJyVUpGRU5mamUtOXhZaXZtbWMwRFVBdkJJaWl3cnZOUXVMSkVCTjh4YWdWeTF2OGtZaS1TakpoaEJ5MGpObkRHRU5BRGxmRnk3U2k4c0ZhcFhQUVBTRi1ReGxBY1JIcU1LMnhpZ2ZGVVYtLTVaeVhuUlRVVWFMV1VTVHRJLXBJMGt1SWsxcG05Z1hIZzJNVE5CbDNELUptSlQ5WjBzVUdyalZ6MV8tcnA1QTQiLCJpZCI6ImZjXzFWb3hhOGZlQnRlMnF0c1ByNGY4MkE4XzEifQ=="}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/related-questions', {'next_page_token': 'eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5ZUcxRWN6QXROVEp0ZUZWRFRWSnBNRnB6ZFhSblZGcGxSVmw2WDJSd1FSSVhNVlp2ZUdFNFptVkNkR1V5Y1hSelVISTBaamd5UVRnYUlrRklUakJGTjBWM1pGcG5hM0ZZV0d4MlJUQTBOV2t6UWxwSmRGWmxURlJaWkhjIiwiZmN2IjoiMyIsImVpIjpudWxsLCJxYyI6IkNoeG9iM2NnWkc5bGN5QmpiMlptWldVZ1lXWm1aV04wSUhOc1pXVndFQUFZQVgzdTVrMF8iLCJxdWVzdGlvbiI6IldoYXQgaXMgdGhlIDIgaG91ciBjb2ZmZWUgcnVsZT8iLCJsayI6IkdoNTNhR0YwSUdseklIUm9aU0F5SUdodmRYSWdZMjltWm1WbElISjFiR1UiLCJicyI6ImM0M1BNUXZDTUJBRllGd3pPV2ZRRzJ4RjNmSUhNamc1aVRnVXg5cGN6ZEdqcVdsSzhkOGJyVUpGRU5mamUtOXhZaXZtbWMwRFVBdkJJaWl3cnZOUXVMSkVCTjh4YWdWeTF2OGtZaS1TakpoaEJ5MGpObkRHRU5BRGxmRnk3U2k4c0ZhcFhQUVBTRi1ReGxBY1JIcU1LMnhpZ2ZGVVYtLTVaeVhuUlRVVWFMV1VTVHRJLXBJMGt1SWsxcG05Z1hIZzJNVE5CbDNELUptSlQ5WjBzVUdyalZ6MV8tcnA1QTQiLCJpZCI6ImZjXzFWb3hhOGZlQnRlMnF0c1ByNGY4MkE4XzEifQ=='})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/related-questions", {
  "next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5ZUcxRWN6QXROVEp0ZUZWRFRWSnBNRnB6ZFhSblZGcGxSVmw2WDJSd1FSSVhNVlp2ZUdFNFptVkNkR1V5Y1hSelVISTBaamd5UVRnYUlrRklUakJGTjBWM1pGcG5hM0ZZV0d4MlJUQTBOV2t6UWxwSmRGWmxURlJaWkhjIiwiZmN2IjoiMyIsImVpIjpudWxsLCJxYyI6IkNoeG9iM2NnWkc5bGN5QmpiMlptWldVZ1lXWm1aV04wSUhOc1pXVndFQUFZQVgzdTVrMF8iLCJxdWVzdGlvbiI6IldoYXQgaXMgdGhlIDIgaG91ciBjb2ZmZWUgcnVsZT8iLCJsayI6IkdoNTNhR0YwSUdseklIUm9aU0F5SUdodmRYSWdZMjltWm1WbElISjFiR1UiLCJicyI6ImM0M1BNUXZDTUJBRllGd3pPV2ZRRzJ4RjNmSUhNamc1aVRnVXg5cGN6ZEdqcVdsSzhkOGJyVUpGRU5mamUtOXhZaXZtbWMwRFVBdkJJaWl3cnZOUXVMSkVCTjh4YWdWeTF2OGtZaS1TakpoaEJ5MGpObkRHRU5BRGxmRnk3U2k4c0ZhcFhQUVBTRi1ReGxBY1JIcU1LMnhpZ2ZGVVYtLTVaeVhuUlRVVWFMV1VTVHRJLXBJMGt1SWsxcG05Z1hIZzJNVE5CbDNELUptSlQ5WjBzVUdyalZ6MV8tcnA1QTQiLCJpZCI6ImZjXzFWb3hhOGZlQnRlMnF0c1ByNGY4MkE4XzEifQ=="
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
	result, err := c.Run(ctx, "google/related-questions", sandbase.Params{
		"next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5ZUcxRWN6QXROVEp0ZUZWRFRWSnBNRnB6ZFhSblZGcGxSVmw2WDJSd1FSSVhNVlp2ZUdFNFptVkNkR1V5Y1hSelVISTBaamd5UVRnYUlrRklUakJGTjBWM1pGcG5hM0ZZV0d4MlJUQTBOV2t6UWxwSmRGWmxURlJaWkhjIiwiZmN2IjoiMyIsImVpIjpudWxsLCJxYyI6IkNoeG9iM2NnWkc5bGN5QmpiMlptWldVZ1lXWm1aV04wSUhOc1pXVndFQUFZQVgzdTVrMF8iLCJxdWVzdGlvbiI6IldoYXQgaXMgdGhlIDIgaG91ciBjb2ZmZWUgcnVsZT8iLCJsayI6IkdoNTNhR0YwSUdseklIUm9aU0F5SUdodmRYSWdZMjltWm1WbElISjFiR1UiLCJicyI6ImM0M1BNUXZDTUJBRllGd3pPV2ZRRzJ4RjNmSUhNamc1aVRnVXg5cGN6ZEdqcVdsSzhkOGJyVUpGRU5mamUtOXhZaXZtbWMwRFVBdkJJaWl3cnZOUXVMSkVCTjh4YWdWeTF2OGtZaS1TakpoaEJ5MGpObkRHRU5BRGxmRnk3U2k4c0ZhcFhQUVBTRi1ReGxBY1JIcU1LMnhpZ2ZGVVYtLTVaeVhuUlRVVWFMV1VTVHRJLXBJMGt1SWsxcG05Z1hIZzJNVE5CbDNELUptSlQ5WjBzVUdyalZ6MV8tcnA1QTQiLCJpZCI6ImZjXzFWb3hhOGZlQnRlMnF0c1ByNGY4MkE4XzEifQ==",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/related-questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `next_page_token` | string | yes | Parameter defines the token needed to show the additional related questions that Google generates when a specific question gets clicked. This token can be found in the [Related…  |

## Details

This API retrieves expanded People Also Ask query results from Google. It requires a next_page_token obtained from a previous Google Search response. The response contains related question strings, follow-up pagination tokens, and detailed links.

### Use cases

- Map user search intent by collecting secondary queries on a target topic.
- Discover common customer queries to build structured website FAQ sections.
- Generate content outlines informed by questions surrounding specific subjects.
- Track branching query recommendations across sequential question expansions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/related-questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5ZUcxRWN6QXROVEp0ZUZWRFRWSnBNRnB6ZFhSblZGcGxSVmw2WDJSd1FSSVhNVlp2ZUdFNFptVkNkR1V5Y1hSelVISTBaamd5UVRnYUlrRklUakJGTjBWM1pGcG5hM0ZZV0d4MlJUQTBOV2t6UWxwSmRGWmxURlJaWkhjIiwiZmN2IjoiMyIsImVpIjpudWxsLCJxYyI6IkNoeG9iM2NnWkc5bGN5QmpiMlptWldVZ1lXWm1aV04wSUhOc1pXVndFQUFZQVgzdTVrMF8iLCJxdWVzdGlvbiI6IldoYXQgaXMgdGhlIDIgaG91ciBjb2ZmZWUgcnVsZT8iLCJsayI6IkdoNTNhR0YwSUdseklIUm9aU0F5SUdodmRYSWdZMjltWm1WbElISjFiR1UiLCJicyI6ImM0M1BNUXZDTUJBRllGd3pPV2ZRRzJ4RjNmSUhNamc1aVRnVXg5cGN6ZEdqcVdsSzhkOGJyVUpGRU5mamUtOXhZaXZtbWMwRFVBdkJJaWl3cnZOUXVMSkVCTjh4YWdWeTF2OGtZaS1TakpoaEJ5MGpObkRHRU5BRGxmRnk3U2k4c0ZhcFhQUVBTRi1ReGxBY1JIcU1LMnhpZ2ZGVVYtLTVaeVhuUlRVVWFMV1VTVHRJLXBJMGt1SWsxcG05Z1hIZzJNVE5CbDNELUptSlQ5WjBzVUdyalZ6MV8tcnA1QTQiLCJpZCI6ImZjXzFWb3hhOGZlQnRlMnF0c1ByNGY4MkE4XzEifQ=="}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `next_page_token` | string | Yes | Parameter defines the token needed to show the additional related questions that Google generates when a specific question gets clicked. This token can be found in the [Related Questions](https://serpapi.com/related-questions) block returned in a regular [Google Search API response](https://serpapi.com/search-api). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "related_questions": [
    {
      "next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5Z...",
      "page_token": "YMIGBXicHVTJsqNGEIywf-RdPJcZeQCBEO_FC0ezIwkklgapL0SzCATNIoRYdPTZn-Cjwx81X2PGh6y8VB6qKrP-_Ifc6vLHr3_nfd8-3r9_H8fx96xpMpL-HjfVd_yY6_j7tSG36x8p6eJP6f6QTU1hIs8Zj...",
      "question": "Why no coffee after 4pm?",
      "serpapi_ai_overview_link": "https://serpapi.com/search.json?engine=google_ai_overview&page_token=YMIGBXicHVTJsqNGEIywf-RdPJcZeQCBEO_FC0ezIwkklgapL0SzCATNIoRYdPTZn-Cjwx81X2PGh6y8VB6qKrP-...",
      "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=google_related_questions&google_domain=google.com&next_page_token=eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtS...",
      "type": "ai_overview"
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:37:46 UTC",
    "google_related_questions_url": "https://www.google.com/async/callback:10041?yv=3&async=qc:Chxob3cgZG9lcyBjb2ZmZWUgYWZmZWN0IHNsZWVwEAAYAX3u5k0_,q:What+is+the+2+hour+coffee+rule%3F,lk:Gh53aGF...",
    "id": "6b315afab779dcfe37c1855d",
    "json_endpoint": "https://serpapi.com/searches/l61ZI0fcvPSBtskK24EzVKi1xbfL3IvHmz3Gr6Wz6W4/6b315afab779dcfe37c1855d.json",
    "markdown_endpoint": "https://serpapi.com/searches/l61ZI0fcvPSBtskK24EzVKi1xbfL3IvHmz3Gr6Wz6W4/6b315afab779dcfe37c1855d.md",
    "prettify_html_file": "https://serpapi.com/searches/l61ZI0fcvPSBtskK24EzVKi1xbfL3IvHmz3Gr6Wz6W4/6b315afab779dcfe37c1855d.prettify",
    "processed_at": "2026-12-27 18:37:46 UTC",
    "raw_html_file": "https://serpapi.com/searches/l61ZI0fcvPSBtskK24EzVKi1xbfL3IvHmz3Gr6Wz6W4/6b315afab779dcfe37c1855d.html",
    "status": "Success",
    "total_time_taken": 0.37
  },
  "search_parameters": {
    "device": "desktop",
    "engine": "google_related_questions",
    "google_domain": "google.com",
    "next_page_token": "eyJvbnMiOiIxMDA0MSIsImZjIjoiRXFFQkNtSkJSRVJpVjJWaFozRndjREJuWm1zNU4yNU1WbkZUWVZka1RUaDZjM2swZFhkR05YUlVWVFl3TWtodVV6Z3RkVlpaYkUxbVgxTjRhSFpNTFdWYWVGWm5kVWh5Z..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `related_questions[].question` | The text of the expanded related question. |
| `related_questions[].next_page_token` | The token required to retrieve further questions branching from this item. |
| `related_questions[].page_token` | The token identifying the specific answer or overview page. |
| `related_questions[].type` | The format type of the answer block associated with the question. |
| `related_questions[].serpapi_link` | The API endpoint URL configured to query deeper questions for this item. |
| `search_metadata.status` | The processing status of the request. |
| `search_metadata.total_time_taken` | The total duration in seconds to process the request. |
| `search_parameters.next_page_token` | The input token provided in the request. |

### Notes

- The next_page_token parameter accepts an encoded string found within the related questions section of a standard search response.
- Every item in the related_questions array includes its own next_page_token for recursive query traversal.
- Responses return an empty related_questions array if Google yields no further branching questions for the supplied token.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/related-questions.json`](../../../catalog/models/google/related-questions.json) · Store page: https://www.sandbase.ai/model/google/related-questions
