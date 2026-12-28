# Google Play App Permissions API: pricing, parameters and code examples

`google-play/app-permissions` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fapp-permissions#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Look up the permissions requested by any Android app on Google Play using its package name. Returns grouped access categories and a complete flat list of required device capabilities.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fapp-permissions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fapp-permissions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/app-permissions", "app_id": "com.whatsapp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/app-permissions', {'app_id': 'com.whatsapp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/app-permissions", {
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
	result, err := c.Run(ctx, "google-play/app-permissions", sandbase.Params{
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

Same call via the path form: `POST /v1/api/google-play/app-permissions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `app_id` | string | yes | The Android package name from the ?id= value of a Play Store URL, such as com.example.app. It is not an Apple App Store numeric ID. Pass the package name, not the full Play URL.  |
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |

## Details

This endpoint retrieves the device permissions required by a specified Google Play application. It outputs permissions organized into functional groups as well as a flat array of all individual permission statements. Requests require an Android package identifier, with optional parameters to control the storefront country and description language.

### Use cases

- Audit privacy and security requirements across competing mobile applications.
- Monitor changes in device access requests between new version releases.
- Verify compliance with enterprise security policies prior to device deployment.
- Benchmark hardware and data access needs across specific app store categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/app-permissions" \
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
  "action": "app_permissions",
  "platform": "google_play",
  "results": {
    "app_id": "com.whatsapp",
    "collected_at": "2026-12-27T14:51:40+00:00",
    "permission_groups": [
      {
        "name": "Device & app history",
        "permissions": [
          "retrieve running apps"
        ]
      }
    ],
    "permissions": [
      "retrieve running apps"
    ],
    "platform": "google_play",
    "url": "https://play.google.com/store/apps/details?id=com.whatsapp"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.app_id` | The Android package identifier of the queried application. |
| `results.collected_at` | The ISO 8601 timestamp recording when the data was retrieved. |
| `results.permission_groups[]` | An array of permission categories requested by the application. |
| `results.permission_groups[].name` | The title of the permission group, such as Calendar or Identity. |
| `results.permission_groups[].permissions[]` | Specific permissions listed under the associated group. |
| `results.permissions[]` | A flat list containing every permission requested by the application. |
| `results.url` | The canonical Google Play Store URL for the application. |

### Notes

- Provide the Android package name extracted from the Play Store URL query string rather than a full URL or numeric identifier.
- Permissions without a formal category are placed into a group object lacking a name value.
- Country codes accept two-letter ISO 3166-1 identifiers and default to us.
- Language settings default to en and determine the localized wording of returned permission labels.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/app-permissions.json`](../../../catalog/models/google-play/app-permissions.json) · Store page: https://www.sandbase.ai/model/google-play/app-permissions
