# Discogs Label API: pricing, parameters and code examples

`discogs/label` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/discogs.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=discogs%2Flabel#inspect)

**Price:** about $0.01 per call · **Modes:** sync

One Discogs label by label ID: name, profile, contact info, parent label, sublabels, external URLs and images.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=discogs%2Flabel#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=discogs%2Flabel#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/label", "label_id": 1}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/label', {'label_id': 1})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("discogs/label", {
  "label_id": 1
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
	result, err := c.Run(ctx, "discogs/label", sandbase.Params{
		"label_id": 1,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/discogs/label` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `label_id` | number | yes | Discogs label ID from search or a release's labels list, or from a discogs.com/label/<id> URL.  |

## Details

This API retrieves metadata for a single record label from Discogs using its numerical identifier. It returns the label name, biographical profile, contact details, related parent and sublabels, external web links, and logo images. You must provide a valid Discogs label ID string in the request.

### Use cases

- Displaying a record label's profile, contact details, and logo on music catalog pages.
- Mapping label hierarchies by extracting affiliated sublabel names and IDs.
- Linking a user to official external websites, Bandcamp pages, or social media for a label.
- Validating label identity and metadata quality during catalog ingestion pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/label" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"label_id": 1}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `label_id` | number | Yes | Discogs label ID from search or a release's labels list, or from a discogs.com/label/<id> URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "contact_info": "Planet E Communications\nP.O. Box 27218\nDetroit, Michigan, MI 48227\nUSA\n\nPhone: +1 313 874 8729\nFax: +1 313 874 8732\nEmail: info@Planet-e.net",
  "data_quality": "Needs Vote",
  "id": 1,
  "images": [
    {
      "height": 24,
      "thumbnail_url": "https://i.discogs.com/lR5oPW3DP1JBpa3GcanKkdU-4qfvflAxvXFyB3k1kiA/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9MLTEtMTEx/MTA1Mzg2NS5...",
      "type": "primary",
      "url": "https://i.discogs.com/51Fep2wRb9DP599gYx1U0bO68pvLELvmT4pDaRAa1rQ/rs:fit/g:sm/q:90/h:24/w:132/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9MLTEtMTEx/MTA1Mzg2NS5w...",
      "width": 132
    }
  ],
  "name": "Planet E",
  "observed_at_ms": 1797167792022,
  "parent_label": null,
  "profile": "Carl Craig's classic techno label founded in 1991.\n\nOn at least 1 release, Planet E is listed as publisher.",
  "releases_url": null,
  "resource_url": null,
  "source_url": "https://www.discogs.com/label/1",
  "sublabels": [
    {
      "id": 86537,
      "name": "Antidote (4)",
      "resource_url": null
    }
  ],
  "url": "https://www.discogs.com/label/1-Planet-E",
  "urls": [
    "http://planet-e.net"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric Discogs identifier for the record label. |
| `name` | The official display name of the record label. |
| `contact_info` | Mailing address, telephone, fax, and email contact details formatted as a multi-line string. |
| `parent_label` | The parent record company or owning entity, or null if the label is independent or top-level. |
| `sublabels[].id` | The unique numeric Discogs identifier for an associated imprint or sublabel. |
| `sublabels[].name` | The name of an associated imprint or sublabel. |
| `urls[]` | An array of external URLs associated with the label, such as official websites and social profiles. |
| `images[].url` | Direct URL to a full-size label image or logo. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the label data was observed. |

### Notes

- Requires a `label_id` as a string, which can be acquired via the [discogs/search](/apis/discogs/search) endpoint or extracted from a release.
- To retrieve the catalog of music releases issued by this entity, query [discogs/label-releases](/apis/discogs/label-releases) using the returned `id`.
- Fields such as `parent_label`, `releases_url`, and `resource_url` return `null` when not populated in the underlying Discogs record.
- Data comes from Discogs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/label.json`](../../../catalog/models/discogs/label.json) · Store page: https://www.sandbase.ai/model/discogs/label
