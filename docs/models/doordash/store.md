# DoorDash Store Menus and Details API: pricing, parameters and code examples

`doordash/store` · data API · DoorDash · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/doordash.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=doordash%2Fstore#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve store profiles, operating hours, full menus, item pricing, and customer reviews from DoorDash using a store ID.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=doordash%2Fstore#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=doordash%2Fstore#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doordash/store", "store_id": "145565"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doordash/store', {'store_id': '145565'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("doordash/store", {
  "store_id": "145565"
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
	result, err := c.Run(ctx, "doordash/store", sandbase.Params{
		"store_id": "145565",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/doordash/store` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `menu_id` | string |  | Parameter defines the menu to get, for stores with more than one menu (e.g., lunch, dinner, or catering), like the menu picker of DoorDash. By default, DoorDash shows the menu that is open at the time of the search.…  |
| `store_id` | string | yes | Parameter defines the DoorDash store to get. It's the number at the end of the store's DoorDash URL (e.g., 145565 in https://www.doordash.com/store/joe's-pizza-new-york-145565/), also returned as store_id by the…  |
| `next_page_token` | string |  | Parameter defines the next page token. It is used for retrieving more product sections of grocery, convenience, and other retail stores, like scrolling down their page on DoorDash. Up to 7 product sections are returned…  |

## Details

This endpoint extracts structured data from a DoorDash merchant page, covering both restaurants and retail stores. It accepts a store identifier, an optional menu identifier, and an optional pagination token. The response provides venue metadata, available menus, categorized items with prices, and user ratings.

### Use cases

- Track item pricing and catalog changes across restaurant locations.
- Verify store operating schedules and delivery availability windows.
- Analyze consumer feedback and dish popularity ratings.
- Monitor inventory across grocery and convenience store aisles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doordash/store" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"menu_id": "41706", "store_id": "145565"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `store_id` | string | Yes | Parameter defines the DoorDash store to get. It's the number at the end of the store's DoorDash URL (e.g., 145565 in https://www.doordash.com/store/joe's-pizza-new-york-145565/), also returned as store_id by the [DoorDash Search API](https://serpapi.com/doordash-search-api). |
| `menu_id` | string | No | Parameter defines the menu to get, for stores with more than one menu (e.g., lunch, dinner, or catering), like the menu picker of DoorDash. By default, DoorDash shows the menu that is open at the time of the search. The menus of the store and their IDs are in menus. With a menu ID the store doesn't have, the store and its menus are returned without menu_sections. |
| `next_page_token` | string | No | Parameter defines the next page token. It is used for retrieving more product sections of grocery, convenience, and other retail stores, like scrolling down their page on DoorDash. Up to 7 product sections are returned per page. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token. It must be used with the same store_id as the search it comes from. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "menu_sections": [
    {
      "menu_items": [
        {
          "badge": "#1 Most liked",
          "description": "Joe's pepperoni pie.",
          "extracted_price": 34.0,
          "item_id": "2762157",
          "liked_percentage": 87,
          "link": "https://www.doordash.com/store/145565/item/2762157/",
          "price": "$34.00",
          "reviews": 972,
          "thumbnail": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/photos/17452b4c-0425-48c2-9...",
          "title": "Pepperoni Pie"
        }
      ],
      "title": "Featured Items"
    }
  ],
  "menus": [
    {
      "hours": "10:00 AM - 2:25 AM",
      "menu_id": "41706",
      "selected": true,
      "serpapi_link": "https://serpapi.com/search.json?engine=doordash_store&menu_id=41706&store_id=145565",
      "title": "Full Menu"
    }
  ],
  "place_results": {
    "address": "1435 Broadway, New York, NY 10018",
    "bio": "“Since 1975, Joe’s Pizza is the Greenwich Village Institution. Famous for over 50 years.”",
    "categories": [
      "Italian"
    ],
    "currency": "USD",
    "dashpass": true,
    "gps_coordinates": {
      "latitude": 40.75396783923334,
      "longitude": -73.98689600827085
    },
    "link": "https://www.doordash.com/store/145565/",
    "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/restaurant/cover_square/Joe...",
    "open_state": "Accepting DoorDash orders until 2:25 AM",
    "operating_hours": {
      "friday": "10 AM - 4:45 AM",
      "monday": "10 AM - 2:45 AM",
      "saturday": "10 AM - 4:45 AM",
      "sunday": "10 AM - 2:45 AM",
      "thursday": "10 AM - 3:45 AM",
      "tuesday": "10 AM - 2:45 AM",
      "wednesday": "10 AM - 2:45 AM"
    },
    "ordering_hours": {
      "friday": "10 AM - 4:25 AM",
      "monday": "10 AM - 2:25 AM",
      "saturday": "10 AM - 4:25 AM",
      "sunday": "10 AM - 2:25 AM",
      "thursday": "10 AM - 3:25 AM",
      "tuesday": "10 AM - 2:25 AM",
      "wednesday": "10 AM - 2:25 AM"
    },
    "phone": "+16465594878",
    "pickup_time": "15 min",
    "price": "$",
    "rating": 4.5,
    "reviews": 17185,
    "service_options": {
      "catering": false,
      "delivery": true,
      "group_orders": true,
      "pickup": true,
      "scheduled_orders": true
    },
    "store_id": "145565",
    "thumbnail": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/store/header/19846.jpg",
    "title": "Joe's Pizza",
    "type": "Pizzeria",
    "user_reviews": {
      "most_relevant": [
        {
          "contributions": 1,
          "description": "We went Friday night when we got in to Times Square. We had 3 or 4 different popular ones around including John's, Bleeker, and Lindustre. We felt that Joe's...",
          "iso_date": "2026-07-17T21:48:25Z",
          "rating": 4.0,
          "review_id": "9cf41885-b9e5-40cd-8a28-0342640486c8",
          "source": "DoorDash",
          "username": "J B"
        }
      ]
    },
    "written_reviews": 271
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:33:56 UTC",
    "doordash_store_url": "https://www.doordash.com/store/145565/",
    "id": "6b315a1491b2638276eb344e",
    "json_endpoint": "https://serpapi.com/searches/Jo5RSm3xyeD2MbOYa5cuaVJVO_01F_Yd5WfhB7DPLYQ/6b315a1491b2638276eb344e.json",
    "markdown_endpoint": "https://serpapi.com/searches/Jo5RSm3xyeD2MbOYa5cuaVJVO_01F_Yd5WfhB7DPLYQ/6b315a1491b2638276eb344e.md",
    "prettify_html_file": "https://serpapi.com/searches/Jo5RSm3xyeD2MbOYa5cuaVJVO_01F_Yd5WfhB7DPLYQ/6b315a1491b2638276eb344e.prettify",
    "processed_at": "2026-12-27 18:33:56 UTC",
    "raw_html_file": "https://serpapi.com/searches/Jo5RSm3xyeD2MbOYa5cuaVJVO_01F_Yd5WfhB7DPLYQ/6b315a1491b2638276eb344e.html",
    "status": "Success",
    "total_time_taken": 0.75
  },
  "search_parameters": {
    "engine": "doordash_store",
    "menu_id": "41706",
    "store_id": "145565"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `place_results.title` | The name of the store or restaurant. |
| `place_results.address` | The physical street address of the location. |
| `place_results.operating_hours` | The daily open and close hours for the store. |
| `menus[].menu_id` | Unique identifier for a specific store menu. |
| `menu_sections[].title` | The category or section title within the active menu. |
| `menu_sections[].menu_items[].item_id` | Unique identifier for the individual product or dish. |
| `menu_sections[].menu_items[].extracted_price` | Numerical price value for the item. |
| `place_results.user_reviews.most_relevant[].rating` | Star rating assigned by the reviewer. |

### Notes

- The store_id is the numeric value located at the end of a DoorDash store web address.
- For retail and grocery stores, use next_page_token with the original store_id to retrieve up to 7 additional product sections per page.
- If an invalid menu_id is submitted, the response returns the venue metadata without menu_sections.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doordash/store.json`](../../../catalog/models/doordash/store.json) · Store page: https://www.sandbase.ai/model/doordash/store
