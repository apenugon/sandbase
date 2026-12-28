# Package Registry Docker Images by Publisher API: pricing, parameters and code examples

`package-registry/docker-publisher` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-publisher#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

List public Docker Hub container repositories for a specified user or organization name, including download counts and star metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-publisher#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-publisher#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/docker-publisher", "publisher": "grafana"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/docker-publisher', {'publisher': 'grafana'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/docker-publisher", {
  "publisher": "grafana"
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
	result, err := c.Run(ctx, "package-registry/docker-publisher", sandbase.Params{
		"publisher": "grafana",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/docker-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publisher` | string | yes | Docker Hub organization or user name, such as grafana or bitnami; library lists the official images.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public Docker container repositories belonging to an organization or user account. Each record provides metadata such as pull totals, star counts, descriptions, and direct URLs. Supply a publisher name, or use library to view official Docker repositories.

### Use cases

- Track download volume and popularity metrics across an organization's container repositories.
- Inventory all public container images maintained by a software vendor.
- Compare star ratings across official container images in the library namespace.
- Inspect repository descriptions and URLs for images from a targeted account.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/docker-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publisher": "grafana"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publisher` | string | Yes | Docker Hub organization or user name, such as grafana or bitnami; library lists the official images. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "docker_publisher",
  "count": 20,
  "next_page_token": "pt1.P_zocLpifao9POmUzmG0PDIiRpBpaCUfoHi1q4Ys6jHr_hEHPQtOj9cPSfcdaHZxm4HwEl_LTH4teE1hFEJuQvkF5wwVGKSZ8lvB8VgdAd752PiNUbDZ8UpnRYKWAa7GCK6dMSdaSec3VP1QdhDzVNu4L...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Public repository metadata from Docker Hub v2 API (https://hub.docker.com/v2/).",
      "collected_at": "2026-12-27T14:54:38+00:00",
      "description": "The official Grafana docker container",
      "is_official": false,
      "license": "Public-Registry-Metadata",
      "namespace": "grafana",
      "platform": "package_registry",
      "pull_count": 5441042445,
      "rank": 1,
      "repository": "grafana/grafana",
      "source": "docker_hub",
      "star_count": 3602,
      "total_count": 195,
      "url": "https://hub.docker.com/r/grafana/grafana"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of repository records returned in the current page. |
| `next_page_token` | Opaque string used as page_token in the next request to fetch the subsequent page. |
| `results[].repository` | Full namespace and repository name of the container image. |
| `results[].description` | Summary text describing the container image. |
| `results[].pull_count` | Cumulative number of times the image repository was downloaded. |
| `results[].star_count` | Number of stars given to the repository by Docker Hub users. |
| `results[].is_official` | Boolean indicator showing whether the repository is an official Docker image. |
| `results[].url` | Direct link to the repository page on Docker Hub. |

### Notes

- Set publisher to an organization or username, or enter library to retrieve official images.
- Results return up to 20 repositories per request.
- Supply next_page_token as the page_token query parameter to retrieve the next page until has_more is false.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/docker-publisher.json`](../../../catalog/models/package-registry/docker-publisher.json) · Store page: https://www.sandbase.ai/model/package-registry/docker-publisher
