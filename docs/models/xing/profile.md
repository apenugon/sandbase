# XING Profile and Job Details API: pricing, parameters and code examples

`xing/profile` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve profile information or job posting details from XING using a target page link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/profile", "url": "https://www.xing.com/profile/Lars_Hinrichs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/profile', {'url': 'https://www.xing.com/profile/Lars_Hinrichs'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xing/profile", {
  "url": "https://www.xing.com/profile/Lars_Hinrichs"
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
	result, err := c.Run(ctx, "xing/profile", sandbase.Params{
		"url": "https://www.xing.com/profile/Lars_Hinrichs",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xing/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target XING URL. The job_detail action requires a /jobs/ link, while the profile action requires a /profile/ link; these object types cannot be used interchangeably.  |

## Details

This endpoint extracts structured data from a specified XING profile or job page. It requires a direct URL pointing to either a /profile/ or /jobs/ path. For user profiles, it returns personal background, employment history, spoken languages, and listed skills.

### Use cases

- Extract candidate employment history and language proficiencies for recruiting workflows.
- Verify professional titles and current employers for business intelligence research.
- Enrich contact records with location details and listed professional skills.
- Analyze career progressions across past roles and organizations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.xing.com/profile/Lars_Hinrichs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target XING URL. The job_detail action requires a /jobs/ link, while the profile action requires a /profile/ link; these object types cannot be used interchangeably. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "xing",
  "results": {
    "avatar_url": "https://profile-images.xing.com/images/8e9591eb8417c8a8f259270b0aa2dfb0-2/lars-hinrichs.1024x1024.jpg",
    "city": "Hamburg",
    "country": "Germany",
    "current_company": "Deutsche Telekom AG",
    "current_title": "Member of the Supersisory Board",
    "headline": "Member of the Supersisory Board",
    "interests": [
      "Yoga"
    ],
    "is_premium": true,
    "languages": [
      {
        "level": "First Language",
        "name": "German"
      }
    ],
    "location": "Hamburg, Germany",
    "name": "Lars Hinrichs",
    "platform": "xing",
    "skills": [
      "new finance product - for geeks only"
    ],
    "timeline": [
      {
        "organization": "Deutsche Telekom AG",
        "period": "Current 13 years and 3 months, since Oct 2013",
        "title": "Member of the Supersisory Board"
      }
    ],
    "url": "https://www.xing.com/profile/Lars_Hinrichs",
    "username": "Lars_Hinrichs"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The full name of the user. |
| `results.headline` | The primary professional headline displayed on the profile. |
| `results.current_company` | The organization where the user currently works. |
| `results.location` | The geographical city and country associated with the user. |
| `results.is_premium` | Indicates whether the account has a premium membership tier. |
| `results.skills[]` | A professional skill or competency listed on the profile. |
| `results.languages[].name` | The name of a language spoken by the user. |
| `results.languages[].level` | The proficiency rating reported for the language. |
| `results.timeline[].organization` | The company or institution associated with a career history entry. |
| `results.timeline[].period` | The duration and start timeframe for a specific role. |

### Notes

- The url parameter must point to a specific XING /profile/ or /jobs/ link.
- Profile and job URLs are distinct object types and cannot be used interchangeably.
- Career history items list both current and past roles alongside reported duration strings.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/profile.json`](../../../catalog/models/xing/profile.json) · Store page: https://www.sandbase.ai/model/xing/profile
