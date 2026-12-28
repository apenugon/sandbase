# Package Registry Docker Image Tags API: pricing, parameters and code examples

`package-registry/docker-tags` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-tags#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List image tags, digests, and architecture metadata for a Docker Hub repository.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-tags#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-tags#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/docker-tags", "repository": "nginx"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/docker-tags', {'repository': 'nginx'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/docker-tags", {
  "repository": "nginx"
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
	result, err := c.Run(ctx, "package-registry/docker-tags", sandbase.Params{
		"repository": "nginx",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/docker-tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Only tags whose name contains this text, such as alpine or 3.13. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `repository` | string | yes | Docker Hub image such as grafana/grafana; official images can be written as just nginx. A hub.docker.com link also works. An image that does not exist returns an empty result.  |

## Details

This endpoint returns tags associated with a specified Docker Hub image, ordered with the most recently updated tags first. It requires an image repository identifier or URL and supports optional filtering by tag name. Each response includes 20 tags per page alongside image size, digest, and architecture details.

### Use cases

- Find available image tags for a specific base image before configuring container builds.
- Filter repository tags to locate releases targeted to specific distributions like Alpine.
- Check supported hardware architectures and operating systems for third-party container images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/docker-tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repository": "nginx"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `repository` | string | Yes | Docker Hub image such as grafana/grafana; official images can be written as just nginx. A hub.docker.com link also works. An image that does not exist returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `tag` | string | No | Only tags whose name contains this text, such as alpine or 3.13. Optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "docker_tags",
  "count": 20,
  "next_page_token": "pt1.xF5ov7U411fTz1VyVdTd-EBiWEraFcqb1SSJBcKKIxF16GCnd81BVvXPJK_6bNyBb5rohsPOPcxg61oXkScjUcfzWsbnBhkvT5afJBgvQr--jUQJCY7f0nWhmERPuOnL766gF0Q_Da4nnSt7cf8HAefll...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "package_registry",
  "results": [
    {
      "architectures": [
        "386"
      ],
      "attribution": "Public repository metadata from Docker Hub v2 API (https://hub.docker.com/v2/).",
      "collected_at": "2026-12-27T14:54:37+00:00",
      "digest": "sha256:ce19b4fca0fc70ae4e03b71d56d3be6703f458e6a778ce87c7380b37550be5e5",
      "license": "Public-Registry-Metadata",
      "operating_systems": [
        "linux"
      ],
      "platform": "package_registry",
      "pulled_at": "2026-12-27T14:52:19+00:00",
      "pushed_at": "2026-12-24T07:52:17+00:00",
      "rank": 1,
      "repository": "library/nginx",
      "size_bytes": 75901261,
      "source": "docker_hub",
      "status": "active",
      "tag": "stable-trixie-perl",
      "total_count": 1465,
      "updated_at": "2026-12-24T07:52:17+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].tag` | Name of the container image tag. |
| `results[].digest` | SHA256 digest identifying the specific image manifest. |
| `results[].size_bytes` | Total size of the image layers in bytes. |
| `results[].architectures[]` | Hardware CPU architectures supported by the image tag. |
| `results[].operating_systems[]` | Operating systems compatible with the image tag. |
| `results[].pushed_at` | ISO timestamp indicating when the tag was uploaded. |
| `results[].updated_at` | ISO timestamp indicating when the tag record was last modified. |
| `next_page_token` | Opaque string passed into page_token to retrieve the subsequent batch of tags. |

### Notes

- Official images can be specified as a single name like nginx, while community images require the user/repo format such as grafana/grafana.
- Each request delivers up to 20 results ordered by the latest updated timestamp.
- To read subsequent pages, pass next_page_token into page_token without modifying any other parameters.
- Repositories that do not exist return an empty results list.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/docker-tags.json`](../../../catalog/models/package-registry/docker-tags.json) · Store page: https://www.sandbase.ai/model/package-registry/docker-tags
