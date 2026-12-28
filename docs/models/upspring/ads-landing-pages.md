# Upspring Ads Landing Pages API: pricing, parameters and code examples

`upspring/ads-landing-pages` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upspring.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upspring%2Fads-landing-pages#inspect)

**Price:** about $0.05 per call · **Modes:** sync

Use to find the landing pages brands return their Meta ads to, by type, market or language.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fads-landing-pages#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upspring%2Fads-landing-pages#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-landing-pages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/ads-landing-pages', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upspring/ads-landing-pages", {});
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
	result, err := c.Run(ctx, "upspring/ads-landing-pages", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upspring/ads-landing-pages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free text up to 100 characters: brand names, domains and URLs, page titles and page types.  |
| `sort` | string |  | rank (strongest first, default), share of the brand's active ads, or recent.  |
| `limit` | number |  | Pages per page, 1 to 50. Default 25.  |
| `active` | string |  | true (default) for pages with a running ad, all to include the rest.  |
| `cursor` | string |  | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused.  |
| `category` | string |  | One category id within a vertical, from taxonomy/verticals.  |
| `language` | string |  | Comma-separated page languages: de, en, es, fr, it, nl, pt.  |
| `vertical` | string |  | One vertical id.  |
| `countries` | string |  | Comma-separated ISO country codes, for example US or US,GB: only pages with an active ad in those markets or one that runs everywhere. Omit for every market.  |
| `page_type` | string |  | One page type id, for example the_pdp_classic.  |
| `advertiser_id` | string |  | Only this advertiser's pages.  |

## Details

This API returns landing pages associated with Meta ad campaigns, including page metadata, traffic share metrics, and full or preview screenshots. It accepts query filters for keywords, advertiser IDs, taxonomy verticals, target countries, languages, and page types.

### Use cases

- Track the specific landing page templates and layouts direct competitors use for paid acquisition.
- Identify top landing pages by ad traffic share within a specific retail or service vertical.
- Collect desktop and mobile preview screenshots of email capture pages running in specific target markets.
- Audit active landing page URLs and metadata for a designated advertiser ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/ads-landing-pages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Free text up to 100 characters: brand names, domains and URLs, page titles and page types. |
| `advertiser_id` | string | No | Only this advertiser's pages. |
| `vertical` | string | No | One vertical id. |
| `category` | string | No | One category id within a vertical, from taxonomy/verticals. |
| `page_type` | string | No | One page type id, for example the_pdp_classic. |
| `countries` | string | No | Comma-separated ISO country codes, for example US or US,GB: only pages with an active ad in those markets or one that runs everywhere. Omit for every market. |
| `language` | string | No | Comma-separated page languages: de, en, es, fr, it, nl, pt. |
| `active` | string | No | true (default) for pages with a running ad, all to include the rest. |
| `sort` | string | No | rank (strongest first, default), share of the brand's active ads, or recent. |
| `limit` | number | No | Pages per page, 1 to 50. Default 25. |
| `cursor` | string | No | meta.next_cursor from the previous page, verbatim. return the same filters with it; a cursor replayed with changed filters is refused. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "active_ad_count": 427,
      "advertiser": {
        "advertiser_id": "335963307560",
        "logo_url": "https://storage.googleapis.com/the-core-assets/the-core/brand/335963307560/profile.jpg",
        "name": "AliExpress",
        "vertical": "marketplace",
        "vertical_label": "Marketplace"
      },
      "captured_at": "2026-11-05T14:59:40.960Z",
      "destination_type": null,
      "display_url": "aliexpress.com",
      "fetched_at": "2026-11-05T14:58:54.120Z",
      "is_active": true,
      "page_id": "d2aa11f0e3baccbb",
      "page_type": {
        "id": "the_homepage",
        "label": "Homepage"
      },
      "screenshots": {
        "desktop": {
          "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/clean-desktop-full.jpg",
          "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/clean-desktop-preview.jpg"
        },
        "mobile": {
          "full_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/mobile-full.jpg",
          "preview_url": "https://storage.googleapis.com/the-core-assets/the-core/lps/335933c18bd5/mobile-preview.jpg"
        }
      },
      "title": "AliExpress - Affordable Chinese Stores & Free Shipping - Online Shopping",
      "traffic_share": 0.5030457,
      "url": "http://www.aliexpress.com/"
    }
  ],
  "meta": {
    "next_cursor": "eyJ2IjoxLCJ0IjoiYiIsIm8iOjI1LCJmIjoiMjJiYTExYmJjZmMwYzZiYyJ9"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].page_id` | Unique alphanumeric identifier for the captured landing page. |
| `data[].url` | Full destination URL where the ad directs traffic. |
| `data[].title` | HTML title tag of the landing page at capture time. |
| `data[].active_ad_count` | Count of currently running ads directing users to this landing page. |
| `data[].traffic_share` | Proportion of the advertiser's total active ad volume directed to this page, expressed as a decimal from 0 to 1. |
| `data[].advertiser.name` | Display name of the brand running the advertisements. |
| `data[].page_type.id` | Categorical identifier representing the page format, such as the_homepage or the_email_capture. |
| `data[].screenshots.desktop.preview_url` | URL pointing to the generated preview screenshot of the landing page on desktop. |
| `data[].screenshots.mobile.full_url` | URL pointing to the full-length captured screenshot of the landing page on mobile devices. |
| `meta.next_cursor` | Opaque pagination cursor string to pass into the next request to retrieve subsequent results. |

### Notes

- Pagination uses cursor-based navigation; pass `meta.next_cursor` as the `cursor` parameter while maintaining all original filter parameters to prevent request rejection.
- Filter by specific category hierarchies using identifiers obtained from [upspring/taxonomy-verticals](/apis/upspring/taxonomy-verticals).
- Fetch deep details for an individual landing page using its `page_id` via [upspring/ads-landing-page](/apis/upspring/ads-landing-page).
- Page sizes can range from 1 to 50 results per request, defaulting to 25.
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/ads-landing-pages.json`](../../../catalog/models/upspring/ads-landing-pages.json) · Store page: https://www.sandbase.ai/model/upspring/ads-landing-pages
