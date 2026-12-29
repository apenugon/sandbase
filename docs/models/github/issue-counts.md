# GitHub Issue Counts API: pricing, parameters and code examples

`github/issue-counts` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Fissue-counts#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for the given state plus one count per requested label, from GitHub's issue search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Fissue-counts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Fissue-counts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/issue-counts", "repo": "avelino/awesome-go"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/issue-counts', {'repo': 'avelino/awesome-go'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/issue-counts", {
  "repo": "avelino/awesome-go"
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
	result, err := c.Run(ctx, "github/issue-counts", sandbase.Params{
		"repo": "avelino/awesome-go",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/issue-counts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern:…  |
| `repo` | string |  | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern:…  |
| `owner` | string |  | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: `^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$`.  |
| `state` | string |  | Issue state to match.  |
| `labels` | array |  | Labels to count separately, one search each.  |

## Details

The GitHub Issue Counts API returns exact counts of repository issues, explicitly excluding pull requests. It provides the total count for a given issue state, along with individual counts for specified labels. Callers must identify the target repository using either a repository string, an owner and repository pair, or a GitHub URL.

### Use cases

- Audit the backlog size of a project without skewing metrics with active pull requests.
- Track the distribution of critical bug reports by querying specific bug labels.
- Display real-time issue statistics on public project status dashboards.
- Monitor issue resolution progress across sprints by comparing open and closed issue states.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/issue-counts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repo": "avelino/awesome-go"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `labels` | array<string> | No | Labels to count separately, one search each. |
| `owner` | string | No | Repository owner (user or organization), paired with `repo` as the repository name, for example `owner: "firecrawl"`, `repo: "firecrawl"`. Pattern: `^@?[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$`. |
| `repo` | string | No | Repository as `owner/name` (for example `firecrawl/firecrawl`), or the repository name when paired with `owner`. Provide `repo` (optionally with `owner`) or `url`. Pattern: `^@?/?(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/)?[A-Za-z0-9._-]{1,100}(?:\.git)?/?$`. |
| `state` | string | No | Issue state to match. |
| `url` | string | No | HTTPS github.com/{owner}/{name} URL; deeper paths (issues, tree, ...) are accepted and reduced to the repository. Provide exactly one of repo or url. Pattern: ^(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}(?:[/?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "by_label": [],
  "observed_at_ms": 1797262174523,
  "repo": "avelino/awesome-go",
  "source_url": "https://github.com/avelino/awesome-go/issues?q=is%3Aissue+is%3Aopen",
  "state": "open",
  "total": 5,
  "total_incomplete_results": false,
  "upstream_requests": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `by_label` | An array containing issue counts grouped by each requested label. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the count was recorded. |
| `repo` | The GitHub repository identifier in 'owner/name' format. |
| `source_url` | The web URL to the GitHub search query used to calculate the counts. |
| `state` | The issue lifecycle state evaluated in the search, such as 'open'. |
| `total` | The total number of issues matching the specified state, excluding pull requests. |
| `total_incomplete_results` | A boolean indicating whether the upstream search timed out or returned partial results. |
| `upstream_requests` | The number of search requests executed against GitHub to generate the response. |

### Notes

- Provide either `repo` (optionally combined with `owner`) or a full GitHub `url`, but not both.
- You can supply up to 5 labels in the `labels` array per request; to discover valid label names first, consult [github/labels](labels.md).
- Each call makes 1 base search plus 1 additional search per requested label, which increments `upstream_requests`.
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/issue-counts.json`](../../../catalog/models/github/issue-counts.json) · Store page: https://www.sandbase.ai/model/github/issue-counts
