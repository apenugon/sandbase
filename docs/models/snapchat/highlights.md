# Snapchat Profile Story Highlights API: pricing, parameters and code examples

`snapchat/highlights` · data API · Snapchat · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/snapchat.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=snapchat%2Fhighlights#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

Get permanent Story highlights from a Snapchat profile using a username or profile URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002459 |
| limit=100 | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fhighlights#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=snapchat%2Fhighlights#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "snapchat/highlights", "username": "mrbeast"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('snapchat/highlights', {'username': 'mrbeast'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("snapchat/highlights", {
  "username": "mrbeast"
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
	result, err := c.Run(ctx, "snapchat/highlights", sandbase.Params{
		"username": "mrbeast",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/snapchat/highlights` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `username` | string | yes | A Snapchat username such as nba, with or without @, or a snapchat.com/@username or snapchat.com/add/username link. It reads the Highlights saved on the profile; the Stories up right now, which last 24 hours, are in…  |

## Details

This endpoint returns saved Story highlights from a public Snapchat account. It takes a Snapchat username or profile URL and returns metadata alongside direct media links for each snap inside the highlight.

### Use cases

- Archive permanent video and photo highlights from specific creator profiles.
- Monitor media themes and topics featured on brand profile pages.
- Track the count of snaps and posting dates across public profile collections.
- Extract direct media URLs from profile highlights for offline media analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/snapchat/highlights" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "mrbeast"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Snapchat username such as nba, with or without @, or a snapchat.com/@username or snapchat.com/add/username link. It reads the Highlights saved on the profile; the Stories up right now, which last 24 hours, are in stories. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "highlights",
  "count": 6,
  "platform": "snapchat",
  "results": [
    {
      "author_name": "MrBeast",
      "author_url": "https://www.snapchat.com/@mrbeast",
      "cover_url": "https://cf-st.sc-cdn.net/d/sZh6eCQrmNyLs7ruapwZw.410.IRZXSOY?mo=GjsaFDIBBDoBfUIGCPWEzb0GSAJQXmABWhBEZkxhcmdlVGh1bWJuYWlsogEQCJoDIgsSACoHSVJaWFNPWQ%3D%3D&uc=94",
      "id": "91542d31-c91b-495c-b144-5e56650cb070",
      "platform": "snapchat",
      "posted_at": "2025-02-17T14:05:36+00:00",
      "snap_count": 1,
      "snaps": [
        {
          "id": "d81d04a6-63f6-49a2-ae99-af4481e6ddd1",
          "media_type": "video",
          "media_url": "https://cf-st.sc-cdn.net/d/sZh6eCQrmNyLs7ruapwZw.1322.IRZXSOY?mo=GocBGhQyAQQ6AX1CBgj1hM29BkgCUF5gAVoHRGZNZWRpYaIBYAiqChJOCkwI0dTJASABSkEKPKkBTEY9Njo7Ly5QPykx...",
          "thumbnail_url": "https://cf-st.sc-cdn.net/d/sZh6eCQrmNyLs7ruapwZw.410.IRZXSOY?mo=GjsaFDIBBDoBfUIGCPWEzb0GSAJQXmABWhBEZkxhcmdlVGh1bWJuYWlsogEQCJoDIgsSACoHSVJaWFNPWQ%3D%3D&uc=94"
        }
      ],
      "title": "mrbeast",
      "url": "https://www.snapchat.com/@mrbeast/highlight/91542d31-c91b-495c-b144-5e56650cb070",
      "username": "mrbeast"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the highlight collection. |
| `results[].title` | Title assigned to the highlight collection. |
| `results[].cover_url` | Direct URL to the cover thumbnail image for the highlight. |
| `results[].posted_at` | Timestamp indicating when the highlight was added, in ISO 8601 format. |
| `results[].snap_count` | Total count of individual snaps contained inside the highlight. |
| `results[].snaps[].id` | Unique identifier for a single snap inside the highlight. |
| `results[].snaps[].media_type` | Format type of the snap asset, such as image or video. |
| `results[].snaps[].media_url` | Direct URL to the snap photo or video file. |
| `results[].snaps[].duration_ms` | Playback duration of the individual snap in milliseconds, when present. |

### Notes

- The username parameter accepts handles with or without an @ symbol, as well as full snapchat.com/@username or snapchat.com/add/username links.
- The limit parameter accepts integer values from 1 to 100, defaulting to 100.
- Snapchat profiles display up to 32 highlights at a time.
- Active 24-hour stories are not returned by this endpoint.

### Pricing

$0.002459 per block of 100 rows: the default 100 rows cost $0.002459, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/snapchat/highlights.json`](../../../catalog/models/snapchat/highlights.json) · Store page: https://www.sandbase.ai/model/snapchat/highlights
