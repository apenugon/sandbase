# Package Registry Docker Image Search API: pricing, parameters and code examples

`package-registry/docker-search` · data API · Package Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/package-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=package-registry%2Fdocker-search#inspect)

**Price:** $0.018 per run in this example (actual price may vary) · **Modes:** sync

Search public Docker Hub images matching a keyword query. Returns repository details including pull counts, star ratings, and official image designations.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=package-registry%2Fdocker-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/docker-search", "keyword": "postgres"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('package-registry/docker-search', {'keyword': 'postgres'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("package-registry/docker-search", {
  "keyword": "postgres"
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
	result, err := c.Run(ctx, "package-registry/docker-search", sandbase.Params{
		"keyword": "postgres",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/package-registry/docker-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words such as http or json, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public Docker Hub container images matching a search term of up to 100 characters. Results include repository names, descriptions, download counts, and official verification status. Paged responses deliver up to 20 repositories per query.

### Use cases

- Locate official container images for databases and server runtimes.
- Compare repository popularity using recorded pull counts and user star ratings.
- Retrieve direct repository links and namespaces for automated container workflows.
- Filter community images from verified official platform images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/package-registry/docker-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "postgres"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words such as http or json, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "docker_search",
  "count": 20,
  "next_page_token": "pt1.YH9KDR-7P13UJAotBdwiD3vZJMMx423mUVn_NtnsFrChL8hvP9jpkPAm37uB9FPa5WX8hPziaXtHQ2bWAE5UQs5CAMsaoLbleSmVJLTbz0gxX_ENyOyFLePPn4CN720UGgIqA8vsIVA9o-w032CgXVGzz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "package_registry",
  "results": [
    {
      "attribution": "Public repository metadata from Docker Hub v2 API (https://hub.docker.com/v2/).",
      "collected_at": "2026-12-27T14:54:32+00:00",
      "description": "The PostgreSQL object-relational database system provides reliability and data integrity.",
      "is_automated": false,
      "is_official": true,
      "license": "Public-Registry-Metadata",
      "namespace": "library",
      "platform": "package_registry",
      "pull_count": 13566927698,
      "rank": 1,
      "repository": "postgres",
      "source": "docker_hub",
      "star_count": 15072,
      "total_count": 53919,
      "url": "https://hub.docker.com/_/postgres"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].repository` | Full name and path of the repository on Docker Hub. |
| `results[].namespace` | User account or organization namespace that owns the repository. |
| `results[].is_official` | Boolean indicator showing whether the image is an official Docker repository. |
| `results[].is_automated` | Boolean indicator showing whether the image builds automatically from a linked code repository. |
| `results[].pull_count` | Total lifetime count of image downloads recorded for the repository. |
| `results[].star_count` | Total number of stars given to the repository by users. |
| `results[].description` | Text summary detailing the container image and its contents. |
| `results[].url` | Direct URL to the repository web page on Docker Hub. |
| `next_page_token` | Pagination string required to retrieve the subsequent page of search results. |

### Notes

- The keyword query accepts up to 100 characters.
- Results contain up to 20 repositories per response page.
- Leave page_token empty for the initial query, then supply next_page_token from the prior response to view subsequent pages.
- The next_page_token field is absent on the final page of results.

### Pricing

$0.018 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/package-registry/docker-search.json`](../../../catalog/models/package-registry/docker-search.json) · Store page: https://www.sandbase.ai/model/package-registry/docker-search
