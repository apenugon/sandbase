# Fiscal.ai Events Transcript API: pricing, parameters and code examples

`fiscal-ai/events-transcript` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fiscal-ai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fiscal-ai%2Fevents-transcript#inspect)

**Price:** about $0.06 per call · **Modes:** sync

Call for what was said on the call, attributed and timed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fevents-transcript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fevents-transcript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/events-transcript", "eventKey": "q3-2026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/events-transcript', {'eventKey': 'q3-2026'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fiscal-ai/events-transcript", {
  "eventKey": "q3-2026"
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
	result, err := c.Run(ctx, "fiscal-ai/events-transcript", sandbase.Params{
		"eventKey": "q3-2026",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fiscal-ai/events-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `eventKey` | string | yes | The q{quarter}-{year} key of the event, for example q3-2026, from the events/ir-events list. A transcript URL is accepted, as are event_key, eventId and resourceId.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

Returns structured transcripts of corporate earnings calls with speaker attribution, section boundaries, and sentence-level timestamps. It requires an event identifier alongside a company identifier such as a ticker and exchange, CIK, or Fiscal identifier.

### Use cases

- Separate prepared remarks by corporate executives from analyst questions and answers during earnings calls.
- Align audio or video recordings with transcript text using sentence-level start and end timestamps.
- Extract statements made specifically by company leadership roles such as the CEO or CFO.
- Analyze call sentiment and word count statistics specifically within the Q&A section.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/events-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companyKey": "NASDAQ_AAPL", "eventKey": "q3-2026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |
| `eventKey` | string | Yes | The q{quarter}-{year} key of the event, for example q3-2026, from the events/ir-events list. A transcript URL is accepted, as are event_key, eventId and resourceId. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "event": {
    "eventDate": "2026-07-30",
    "eventKey": "q3-2026",
    "fiscalQuarter": 3,
    "fiscalYear": 2026
  },
  "sections": [
    {
      "end": 3613.12,
      "sectionType": "qa",
      "start": 1740.42
    }
  ],
  "speakers": [
    {
      "company": "Apple Inc.",
      "label": "Suhasini Chandramouli",
      "name": "Suhasini Chandramouli",
      "role": "Director of Investor Relations",
      "speaker": 1,
      "speakerType": "company_management"
    }
  ],
  "stats": {
    "paragraphCount": 108,
    "sentenceCount": 509,
    "speakerCount": 12
  },
  "transcript": {
    "paragraphs": [
      {
        "end": 62.68,
        "id": "p-0",
        "sentences": [
          {
            "end": 5.949,
            "id": "s-0",
            "speaker": 1,
            "start": 0.272,
            "text": "Good afternoon and welcome to the Apple Q3 fiscal year 2026 earnings conference call."
          }
        ],
        "speaker": 1,
        "start": 0.272,
        "text": "Good afternoon and welcome to the Apple Q3 fiscal year 2026 earnings conference call. My name is Suhasini Chandramouli, Director of Investor Relations. Today..."
      }
    ],
    "text": "[0.27s] Suhasini Chandramouli: Good afternoon and welcome to the Apple Q3 fiscal year 2026 earnings conference call. My name is Suhasini Chandramouli, Direct..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `event.eventKey` | The quarter and year identifier of the call event, formatted as q{quarter}-{year}. |
| `sections[].sectionType` | The category of the call segment, such as "qa" for question-and-answer periods. |
| `sections[].start` | The start time of the section measured in seconds from the beginning of the recording. |
| `speakers[].speaker` | An integer identifier assigned to a specific participant on the call. |
| `speakers[].role` | The corporate title or role of the participant, such as CEO, CFO, or Director of Investor Relations. |
| `stats.paragraphCount` | The total number of spoken paragraphs contained in the call transcript. |
| `transcript.paragraphs[].sentences[].start` | The start timestamp of an individual sentence in seconds. |
| `transcript.paragraphs[].sentences[].speaker` | The integer ID mapping the sentence to an entry in the speakers list. |
| `transcript.paragraphs[].sentences[].text` | The transcribed text of an individual sentence. |
| `transcript.text` | The full unsegmented transcript text with prepended timestamps and speaker names. |

### Notes

- To retrieve valid event keys like `q3-2026`, query [fiscal-ai/events-ir-events](/apis/fiscal-ai/events-ir-events).
- Identify companies using `fscl` for continuity across corporate actions, or pair a `ticker` with its corresponding `exchange`.
- Timestamps (`start` and `end`) across sections, paragraphs, and sentences are expressed as floating-point seconds from call start.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/events-transcript.json`](../../../catalog/models/fiscal-ai/events-transcript.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/events-transcript
