# GitHub Pull Request Details API: pricing, parameters and code examples

`github/pull-detail` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fpull-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata for a GitHub pull request using its URL or repository path and number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fpull-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fpull-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/pull-detail", "url": "https://github.com/openai/whisper/pull/1838"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/pull-detail', {'url': 'https://github.com/openai/whisper/pull/1838'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/pull-detail", {
  "url": "https://github.com/openai/whisper/pull/1838"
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
	result, err := c.Run(ctx, "github/pull-detail", sandbase.Params{
		"url": "https://github.com/openai/whisper/pull/1838",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/pull-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A pull request link; or a repository link or owner/repo together with number.  |
| `number` | integer |  | The pull request number, when url is a repository.  |

## Details

This endpoint returns comprehensive metadata for a GitHub pull request, including branch information, author profiles, commit counts, and merge status. You can query the data by providing a direct pull request URL or by supplying a repository identifier alongside the pull request number.

### Use cases

- Track whether an external contribution has merged into the target repository.
- Audit author and merger accounts for software compliance records.
- Inspect commit counts and branch names to monitor code review pipelines.
- Retrieve base and head commit SHAs to verify build artifacts against source code.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/pull-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/openai/whisper/pull/1838"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A pull request link; or a repository link or owner/repo together with number. |
| `number` | integer | No | The pull request number, when url is a repository. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "pull_detail",
  "platform": "github",
  "results": {
    "author_association": "CONTRIBUTOR",
    "author_avatar_url": "https://avatars.githubusercontent.com/u/19899190?v=4",
    "author_name": "Ryan Heise",
    "author_username": "ryanheise",
    "base_branch": "main",
    "base_sha": "8bc8860694949db53c42ba47ddc23786c2e02a8b",
    "closed_at": "2023-12-18T20:11:17+00:00",
    "commit_count": 4,
    "head_branch": "fix-hallucinations",
    "head_owner_username": "ryanheise",
    "head_repository_name": "whisper",
    "head_sha": "44b7171e9d8551175537e660a563cdf60df0254b",
    "id": "1615930218",
    "is_locked": false,
    "is_merged": true,
    "merge_commit_sha": "ba3f3cd54b0e5b8ce1ab3de13e32122d0d5f98ab",
    "merged_at": "2023-12-18T20:11:17+00:00",
    "merged_by_username": "jongwook",
    "number": 1838,
    "platform": "github",
    "posted_at": "2023-11-24T15:15:32+00:00",
    "repository": "openai/whisper",
    "state": "merged",
    "title": "Skip silence around hallucinations",
    "url": "https://github.com/openai/whisper/pull/1838"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the pull request. |
| `results.state` | The status of the pull request, such as merged or closed. |
| `results.is_merged` | A boolean indicating whether the pull request has been merged. |
| `results.commit_count` | The total number of commits included in the pull request. |
| `results.base_branch` | The target branch where changes are integrated. |
| `results.head_branch` | The source branch containing the proposed changes. |
| `results.author_username` | The GitHub username of the account that opened the pull request. |
| `results.merged_by_username` | The GitHub username of the account that merged the pull request. |

### Notes

- Provide either a full pull request link in `url`, or provide a repository link or owner/repo format in `url` together with the pull request integer in `number`.
- Date and time fields use the ISO 8601 standard with UTC offsets.
- Merge-specific attributes like `merged_at` and `merged_by_username` are empty or null if the pull request remains unmerged.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/pull-detail.json`](../../../catalog/models/github/pull-detail.json) · Store page: https://www.sandbase.ai/model/github/pull-detail
