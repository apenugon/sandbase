# Package Registry Docker Image Details API: pricing, parameters and code examples

`package-registry/docker-image` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-image#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata, popularity metrics, and lifecycle timestamps for a specific public Docker Hub repository using its image name or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-image#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-image#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/docker-image", "repository": "grafana/grafana"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/docker-image', {'repository': 'grafana/grafana'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/docker-image", {
  "repository": "grafana/grafana"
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
	result, err := c.Run(ctx, "package-registry/docker-image", sandbase.Params{
		"repository": "grafana/grafana",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/docker-image` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `repository` | string | yes | Docker Hub image such as grafana/grafana; official images can be written as just nginx. A hub.docker.com link also works. An image that does not exist returns an empty result.  |

## Details

This endpoint retrieves metadata for a single public Docker Hub repository, including pull counts, star counts, descriptions, and modification timestamps. Provide a repository slug such as 'grafana/grafana', an official name like 'nginx', or a direct Docker Hub URL. Nonexistent repositories yield an empty result.

### Use cases

- Audit public container adoption by tracking pull counts and star ratings.
- Verify repository availability and active status prior to running containers.
- Display container summaries and links within developer portals or internal software catalogs.
- Inspect modification timestamps to identify unmaintained or outdated third-party images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/docker-image" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repository": "grafana/grafana"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `repository` | string | Yes | Docker Hub image such as grafana/grafana; official images can be written as just nginx. A hub.docker.com link also works. An image that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "docker_image",
  "platform": "package_registry",
  "results": {
    "attribution": "Public repository metadata from Docker Hub v2 API (https://hub.docker.com/v2/).",
    "content_types": [
      "image"
    ],
    "created_at": "2015-02-06T09:29:43+00:00",
    "description": "The official Grafana docker container",
    "is_automated": false,
    "is_private": false,
    "license": "Public-Registry-Metadata",
    "name": "grafana",
    "namespace": "grafana",
    "platform": "package_registry",
    "pull_count": 5441042445,
    "repository": "grafana/grafana",
    "repository_type": "image",
    "source": "docker_hub",
    "star_count": 3602,
    "status": "active",
    "updated_at": "2026-12-25T02:07:22+00:00",
    "url": "https://hub.docker.com/r/grafana/grafana"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.repository` | The full repository identifier on Docker Hub. |
| `results.description` | A summary text describing the container image. |
| `results.pull_count` | The total count of image downloads. |
| `results.star_count` | The total count of stars awarded by Docker Hub users. |
| `results.status` | The operational state of the repository, such as active. |
| `results.created_at` | The ISO 8601 timestamp indicating when the repository was first registered. |
| `results.updated_at` | The ISO 8601 timestamp of the most recent modification. |
| `results.url` | The direct web link to the repository on Docker Hub. |

### Notes

- Accepts official image names such as 'nginx', namespaced paths like 'grafana/grafana', or full hub.docker.com URLs.
- Returns an empty result object when the specified image is not found.
- Output includes license and attribution metadata that must accompany redistributed data.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/docker-image.json`](../../../catalog/models/package-registry/docker-image.json) · Store page: https://www.sandbase.ai/model/package-registry/docker-image
