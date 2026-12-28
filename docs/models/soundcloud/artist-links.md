# SoundCloud Artist Profile Links API: pricing, parameters and code examples

`soundcloud/artist-links` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-links#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

List the external website URLs and social media links displayed on a SoundCloud artist profile using their profile URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-links", "url": "https://soundcloud.com/skrillex"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-links', {'url': 'https://soundcloud.com/skrillex'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-links", {
  "url": "https://soundcloud.com/skrillex"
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
	result, err := c.Run(ctx, "soundcloud/artist-links", sandbase.Params{
		"url": "https://soundcloud.com/skrillex",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/artist-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The artist's SoundCloud profile link, such as https://soundcloud.com/skrillex, or the numeric artist ID.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the external websites and social networks linked by an artist on their SoundCloud profile. Users supply an artist profile URL or a numeric artist ID. If an artist has not added any external links, the endpoint returns an empty results list.

### Use cases

- Discover an artist's official social media accounts across multiple networks.
- Enrich musician directory entries with personal websites and external profiles.
- Map cross-platform identities for music talent discovery and outreach.
- Track external merchandise, streaming, and tour links listed by artists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/skrillex"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The artist's SoundCloud profile link, such as https://soundcloud.com/skrillex, or the numeric artist ID. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_links",
  "count": 6,
  "platform": "soundcloud",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:53+00:00",
      "network": "facebook",
      "platform": "soundcloud",
      "rank": 1,
      "title": "Facebook",
      "url": "https://www.facebook.com/skrillex"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier of the API action performed. |
| `count` | Total count of external links returned in the response. |
| `platform` | Name of the source audio platform. |
| `results[].collected_at` | Timestamp recording when the profile links were retrieved. |
| `results[].network` | Name of the destination social network or website domain type. |
| `results[].rank` | Display order position of the link on the artist's profile. |
| `results[].title` | Label or display text associated with the link. |
| `results[].url` | Target web address of the external profile or website. |

### Notes

- The url parameter accepts either a full SoundCloud profile URL or a numeric artist ID.
- An artist profile with no external links returns an empty results array with a count of zero.
- The limit parameter caps the number of items returned in the response array.

### Pricing

$0.001249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-links.json`](../../../catalog/models/soundcloud/artist-links.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-links
