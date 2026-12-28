# GitHub Repository Commits API: pricing, parameters and code examples

`github/repository-commits` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Frepository-commits#inspect)

**Price:** $0.036–$0.144 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List commit history for a GitHub repository URL or owner/repo string, ordered newest first.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.036 |
| limit=30 | 0.036 |
| limit=100 | 0.144 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-commits#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-commits#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/repository-commits", "url": "https://github.com/pallets/click"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/repository-commits', {'url': 'https://github.com/pallets/click'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/repository-commits", {
  "url": "https://github.com/pallets/click"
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
	result, err := c.Run(ctx, "github/repository-commits", sandbase.Params{
		"url": "https://github.com/pallets/click",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/repository-commits` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A GitHub repository link such as https://github.com/vercel/next.js, or owner/repo.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. default `30`; range 1–100 |
| `branch` | string |  | A branch, tag or commit to start from, such as main; the default branch by default.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns commit history for a specified GitHub repository, starting with the most recent changes. It requires a repository URL or path, with optional parameters for specifying a branch, tag, or commit starting point. Each result includes commit messages, author metadata, timestamps, and parent commit hashes.

### Use cases

- Track recent code changes and commit frequency on a specific repository branch.
- Audit commit verification status and signatures for security compliance.
- Extract commit hashes and messages to automatically assemble release notes.
- Identify individual contributors and their commit timestamps across a project.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/repository-commits" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/pallets/click"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A GitHub repository link such as https://github.com/vercel/next.js, or owner/repo. |
| `branch` | string | No | A branch, tag or commit to start from, such as main; the default branch by default. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "repository_commits",
  "count": 30,
  "next_page_token": "pt1.mnumlgFZt-GSAa4UeJ5Fi05Nt3Dwm_O9l8Qw4f8JIdZAFmXZNYZajumeO-Ar0oT07OKHui4rqGbk0yFHkwc1fuOmfUX0IeotVsEQ8iQvW4s3oYWcJ5hkP40-WMwYACzJwN6M0SEG8vORzlf6vDmjSQL-A...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "github",
  "results": [
    {
      "author_avatar_url": "https://avatars.githubusercontent.com/u/67291205?v=4",
      "author_name": "Rowlando13",
      "author_username": "Rowlando13",
      "authored_at": "2026-12-26T08:45:46+00:00",
      "comment_count": 0,
      "committed_at": "2026-12-26T08:45:46+00:00",
      "committer_username": "web-flow",
      "is_verified": true,
      "parent_shas": [
        "5e7fe86fc6bc30ede57c446953a49ed45e5140aa"
      ],
      "platform": "github",
      "repository": "pallets/click",
      "sha": "fb0a8e1a6283e5267478120a6cc0a01909fff3b0",
      "text": "Organize tests 1 (#3942)",
      "url": "https://github.com/pallets/click/commit/fb0a8e1a6283e5267478120a6cc0a01909fff3b0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].sha` | The unique SHA-1 hash identifying the commit. |
| `results[].text` | The commit message describing the changes. |
| `results[].authored_at` | The ISO 8601 timestamp when the commit was authored. |
| `results[].author_username` | The GitHub username of the person who authored the commit. |
| `results[].committer_username` | The GitHub username of the entity that applied the commit. |
| `results[].is_verified` | A boolean indicating whether the commit has a verified signature. |
| `results[].parent_shas[]` | A list of SHA-1 hashes of the direct parent commits. |
| `results[].url` | The web URL to view the commit on GitHub. |
| `next_page_token` | A token to pass into the next request to fetch the subsequent page of results. |

### Notes

- Accepts a full GitHub repository link or an owner/repo string in the url parameter.
- Defaults to the default branch if the branch parameter is omitted.
- Pagination is handled via page_token, where the next_page_token from the previous response must be passed back with other parameters unchanged.
- The limit parameter controls the number of returned rows, ranging from 1 to 100 with a default of 30.

### Pricing

$0.036 per block of 30 rows: the default 30 rows cost $0.036, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/repository-commits.json`](../../../catalog/models/github/repository-commits.json) · Store page: https://www.sandbase.ai/model/github/repository-commits
