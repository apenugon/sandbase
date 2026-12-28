# Dribbble Designer Profile Shots API: pricing, parameters and code examples

`dribbble/user-shots` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fuser-shots#inspect)

**Price:** $0.028791 per run in this example (actual price may vary) · **Modes:** sync

Get recent shots from a Dribbble designer profile using their username or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.028791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.028791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fuser-shots#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fuser-shots#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/user-shots", "username": "halolab"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/user-shots', {'username': 'halolab'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/user-shots", {
  "username": "halolab"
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
	result, err := c.Run(ctx, "dribbble/user-shots", sandbase.Params{
		"username": "halolab",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/user-shots` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `username` | string | yes | A Dribbble username such as halolab, with or without @, or a profile link.  |

## Details

Retrieve up to 24 shots from the top of a designer's Dribbble profile. The endpoint requires a Dribbble username or profile URL and supports an optional limit parameter. Each item includes the title, direct URL, preview image, and rebound count.

### Use cases

- Display a designer's recent portfolio work on an external personal website.
- Monitor new visual assets released by target design agencies.
- Collect preview images from selected designers for internal design moodboards.
- Review recent work samples when evaluating prospective freelance design candidates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/user-shots" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "halolab"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Dribbble username such as halolab, with or without @, or a profile link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_shots",
  "count": 24,
  "platform": "dribbble",
  "results": [
    {
      "author_name": "HALO LAB",
      "author_username": "halolab",
      "image_url": "https://cdn.dribbble.com/userupload/50025627/file/432ef67e064c347d665fde939896efb6.png?format=webp&resize=400x300&vertical=center",
      "platform": "dribbble",
      "rebound_count": 0,
      "shot_id": "27999981",
      "title": "Fintech Branding for a Savings App ✦ Glint",
      "url": "https://dribbble.com/shots/27999981-Fintech-Branding-for-a-Savings-App-Glint"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of shot items returned in the response. |
| `results[].author_name` | The full display name of the designer or studio. |
| `results[].author_username` | The Dribbble handle of the designer. |
| `results[].image_url` | The direct web address of the shot preview image. |
| `results[].rebound_count` | The number of rebounds associated with this shot. |
| `results[].shot_id` | The unique numeric identifier for the shot. |
| `results[].title` | The headline title of the shot. |
| `results[].url` | The full web page address of the shot on Dribbble. |

### Notes

- Accepts a username with or without an leading @ symbol, or a full profile link.
- Retrieves up to 24 shots in a single request with no subsequent page available.
- The limit parameter only trims the results array and cannot fetch past the top 24 shots.
- Shot metrics such as views and likes are not included in this endpoint.

### Pricing

$0.028791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/user-shots.json`](../../../catalog/models/dribbble/user-shots.json) · Store page: https://www.sandbase.ai/model/dribbble/user-shots
