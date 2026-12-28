# Adyntel Google Ads API: pricing, parameters and code examples

`adyntel/google-ads` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/adyntel.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=adyntel%2Fgoogle-ads#inspect)

**Price:** about $0.112 per call · **Modes:** sync

Read one page of Google search, image, or video ads for a company domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=adyntel%2Fgoogle-ads#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=adyntel%2Fgoogle-ads#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-ads", "company_domain": "nike.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/google-ads', {'company_domain': 'nike.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("adyntel/google-ads", {
  "company_domain": "nike.com"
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
	result, err := c.Run(ctx, "adyntel/google-ads", sandbase.Params{
		"company_domain": "nike.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/adyntel/google-ads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `media_type` | string |  | Creative filter: text, image, video. Omit it for every type. all is not a separate value on this call.  |
| `extract_text` | boolean |  | When true, include text read from the creatives. Costs one extra credit only when ads are returned. The Google guide spells this extract-text; this call sends extract_text.  |
| `company_domain` | string | yes | Company hostname, such as tesla.com.  |
| `continuation_token` | string |  | Token from the previous page. return the same filters again with it.  |

## Details

This API retrieves active and historical Google ads associated with a specified company domain. Requests require a company hostname and can optionally filter by media format or request extracted creative text. Each response returns a page of creative assets, run dates, ad metadata, and pagination details.

### Use cases

- Monitor active ad creatives, formats, and copy used by competitors across Google ad networks.
- Track historical start and last-seen dates for specific marketing campaigns by domain.
- Collect creative image assets and HTML snippets for competitive visual analysis.
- Audit an organization's own advertised domains and verified advertiser entities across regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/google-ads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "nike.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | Company hostname, such as tesla.com. |
| `media_type` | string | No | Creative filter: text, image, video. Omit it for every type. all is not a separate value on this call. |
| `continuation_token` | string | No | Token from the previous page. return the same filters again with it. |
| `extract_text` | boolean | No | When true, include text read from the creatives. Costs one extra credit only when ads are returned. The Google guide spells this extract-text; this call sends extract_text. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads": [
    {
      "advertiser_id": "AR18378488041124659201",
      "advertiser_name": "Nike Retail BV",
      "creative_id": "CR01112585078728294401",
      "format": "Text",
      "last_seen": "2026-12-14",
      "original_url": "https://adstransparency.google.com/advertiser/AR18378488041124659201/creative/CR01112585078728294401?region=anywhere",
      "start": "2025-10-22",
      "variants": [
        {
          "content": "<img src=\"https://tpc.googlesyndication.com/archive/simgad/8464388122549984816\" height=\"204\" width=\"348\">",
          "height": 204,
          "width": 348
        }
      ]
    }
  ],
  "continuation_token": "CgoAP7zmdck6fXhvEhCwMhFUgMqSQvhPB9MAAAAAGgn8+GHm+JbPA4Y=",
  "country_code": "anywhere",
  "total_ad_count": 60000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ads` | List of ad records returned for the requested domain. |
| `ads[].advertiser_id` | Unique Google Ads advertiser identifier string. |
| `ads[].advertiser_name` | Verified legal or trading name of the advertiser entity. |
| `ads[].creative_id` | Unique identifier for the specific ad creative. |
| `ads[].format` | Creative format category, such as Text, image, or video. |
| `ads[].last_seen` | Most recent date the ad was observed running, formatted as YYYY-MM-DD. |
| `ads[].original_url` | Direct URL to view the ad on the Google Ads Transparency Center. |
| `ads[].start` | Earliest date the ad began running, formatted as YYYY-MM-DD. |
| `ads[].variants[].content` | HTML embed snippet containing the creative asset source and dimensions. |
| `continuation_token` | Opaque pagination string used to retrieve the subsequent page of results. |

### Notes

- Paginate through results by passing the returned `continuation_token` alongside the original filter parameters in subsequent requests.
- Filter formats using the `media_type` parameter with values `text`, `image`, or `video`; omit it to receive all media types.
- An empty result returns a `total_ad_count` of 0 or an HTTP 204 status code.
- To inspect ad campaigns across other platforms, see [adyntel/meta-ads-library-advertiser](/apis/adyntel/meta-ads-library-advertiser) or [adyntel/linkedin-company-ads](/apis/adyntel/linkedin-company-ads).
- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/google-ads.json`](../../../catalog/models/adyntel/google-ads.json) · Store page: https://www.sandbase.ai/model/adyntel/google-ads
