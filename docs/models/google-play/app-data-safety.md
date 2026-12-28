# Google Play App Data Safety API: pricing, parameters and code examples

`google-play/app-data-safety` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fapp-data-safety#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Get the declared data safety disclosures, privacy policies, and developer contact details for an Android application using its package name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fapp-data-safety#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fapp-data-safety#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/app-data-safety", "app_id": "com.whatsapp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/app-data-safety', {'app_id': 'com.whatsapp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/app-data-safety", {
  "app_id": "com.whatsapp"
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
	result, err := c.Run(ctx, "google-play/app-data-safety", sandbase.Params{
		"app_id": "com.whatsapp",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/app-data-safety` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `app_id` | string | yes | The Android package name from the ?id= value of a Play Store URL, such as com.example.app. It is not an Apple App Store numeric ID. Pass the package name, not the full Play URL.  |
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |

## Details

This endpoint returns the self-declared data collection and sharing disclosures for a Google Play application, including security practices and developer contact information. It requires an Android package name passed as the app identifier. Optional parameters allow selecting the store country and response language.

### Use cases

- Audit competitor apps for third-party data collection and sharing practices.
- Monitor developer compliance with privacy regulations across different regional storefronts.
- Verify whether an app discloses in-transit encryption and options for users to request account data erasure.
- Extract developer legal identities, websites, and official contact information for vendor risk assessments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/app-data-safety" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "com.whatsapp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | The Android package name from the ?id= value of a Play Store URL, such as com.example.app. It is not an Apple App Store numeric ID. Pass the package name, not the full Play URL. |
| `country` | string | No | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's nationality. For reviews it does not change which reviews come back: reviews vary only with language, so us and gb return the same reviews for the same language. To compare reviews across markets, change language, not only country. Any two-letter ISO 3166-1 country code is accepted. |
| `language` | string | No | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "app_data_safety",
  "platform": "google_play",
  "results": {
    "app_id": "com.whatsapp",
    "collected_at": "2026-12-27T14:51:40+00:00",
    "collected_data": [
      {
        "category": "Contacts",
        "data_type": "Contacts",
        "is_optional": true,
        "purposes_label": "App functionality, Fraud prevention, security, and compliance"
      }
    ],
    "collected_data_label": "Data collected",
    "collects_data": true,
    "developer": "WhatsApp LLC",
    "developer_address": "1 Meta Way\nMenlo Park, CA 94025-1444\nUnited States",
    "developer_email": "android@support.whatsapp.com",
    "developer_id": "5191370068110375942",
    "developer_legal_name": "Meta Platforms, Inc.",
    "developer_phone": "+1 650-853-1300",
    "developer_website": "http://www.whatsapp.com/",
    "icon_url": "https://play-lh.googleusercontent.com/Gqxk4T0uZsDwFp07DE-508hkyvcNmgFuRwPiwTEfF7D7OzGv1FdHDzEyMxNsSBZLOJlGpe3ULvVM2RgrRAlBqA",
    "name": "WhatsApp",
    "platform": "google_play",
    "privacy_policy": "https://www.whatsapp.com/legal/privacy-policy",
    "security_practices": [
      {
        "description": "Your data is transferred over a secure connection",
        "title": "Data is encrypted in transit"
      }
    ],
    "shared_data": [],
    "shared_data_label": "No data shared with third parties",
    "shares_data": false,
    "url": "https://play.google.com/store/apps/datasafety?id=com.whatsapp"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.app_id` | The Android package identifier for the application. |
| `results.collects_data` | Indicates whether the developer declared that the application collects user data. |
| `results.shares_data` | Indicates whether the developer declared that the application shares user data with third parties. |
| `results.collected_data[].category` | The high-level category of user information gathered by the application. |
| `results.collected_data[].data_type` | The specific type of data collected within the category. |
| `results.collected_data[].is_optional` | Indicates whether providing this data type is optional for the user. |
| `results.collected_data[].purposes_label` | The declared reasons and use cases for gathering this data. |
| `results.security_practices[].title` | The title of a declared security practice, such as encryption in transit. |
| `results.privacy_policy` | The direct web link to the developer's official privacy policy. |
| `results.developer_legal_name` | The registered legal entity name associated with the app developer account. |

### Notes

- Pass only the Android package name (such as com.whatsapp) into app_id, not a full URL or numeric store identifier.
- The collects_data and shares_data fields are absent when a developer has not filled out a data safety declaration.
- The country parameter specifies the regional storefront, while the language parameter controls localized labels and text strings.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/app-data-safety.json`](../../../catalog/models/google-play/app-data-safety.json) · Store page: https://www.sandbase.ai/model/google-play/app-data-safety
