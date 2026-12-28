# GitHub Commit Details API: pricing, parameters and code examples

`github/commit-detail` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fcommit-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata and file statistics for a specific GitHub commit using a commit URL or a repository identifier and SHA hash.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fcommit-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fcommit-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/commit-detail", "url": "https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/commit-detail', {'url': 'https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/commit-detail", {
  "url": "https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c"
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
	result, err := c.Run(ctx, "github/commit-detail", sandbase.Params{
		"url": "https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/commit-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sha` | string |  | The commit's SHA, 7 to 40 characters, when url is a repository.  |
| `url` | string | yes | A commit link; or a repository link or owner/repo together with sha.  |

## Details

This endpoint returns commit metadata, author details, parent hashes, and changed file metrics for a specific commit. You can provide either a direct commit URL or supply the repository identifier in the URL field alongside a commit SHA. It lists changed files with line counts and statuses without exposing the underlying source code.

### Use cases

- Tracking repository code churn by inspecting addition and subtraction metrics across specific commits.
- Auditing author and committer identity details alongside commit timestamps.
- Identifying which files changed in a commit and whether the file list was truncated.
- Inspecting parent commit hashes to analyze branch merges and commit ancestry.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/commit-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A commit link; or a repository link or owner/repo together with sha. |
| `sha` | string | No | The commit's SHA, 7 to 40 characters, when url is a repository. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "commit_detail",
  "platform": "github",
  "results": {
    "additions": 16,
    "author_avatar_url": "https://avatars.githubusercontent.com/u/1242887?v=4",
    "author_name": "David Lord",
    "author_username": "davidism",
    "authored_at": "2023-08-17T17:20:12+00:00",
    "branch": "main",
    "committed_at": "2023-08-17T17:20:12+00:00",
    "committer_username": "web-flow",
    "deletions": 15,
    "file_count": 3,
    "files": [
      {
        "additions": 1,
        "deletions": 0,
        "path": "CHANGES.rst",
        "size": "0 Bytes",
        "status": "MODIFIED"
      }
    ],
    "has_more_files": false,
    "parent_shas": [
      "a260ca6fa7675a87dc55c4c79cebad3de2d9ed6d"
    ],
    "platform": "github",
    "repository": "pallets/click",
    "sha": "6e1f6d3052b6459fa3e43392d728376c423a7d4c",
    "text": "completion(fish): add back ; as line endings in fish script (#2570)",
    "url": "https://github.com/pallets/click/commit/6e1f6d3052b6459fa3e43392d728376c423a7d4c"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.sha` | The full SHA-1 hash identifier of the commit. |
| `results.text` | The commit message text. |
| `results.author_name` | The full name of the commit author. |
| `results.additions` | Total count of added lines across all changed files. |
| `results.deletions` | Total count of subtracted lines across all changed files. |
| `results.files[].path` | The relative file path within the repository. |
| `results.files[].status` | The change status assigned to the file, such as MODIFIED. |
| `results.has_more_files` | Indicates whether the commit contains additional changed files omitted from the files array. |

### Notes

- Provide either a full commit URL in url, or supply a repository identifier in url together with a commit hash in sha.
- The sha parameter accepts partial or full commit hashes ranging from 7 to 40 characters.
- The response contains file metrics and change statuses, but excludes source code diffs.
- Large commits set has_more_files to true when only a subset of changed files is returned.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/commit-detail.json`](../../../catalog/models/github/commit-detail.json) · Store page: https://www.sandbase.ai/model/github/commit-detail
