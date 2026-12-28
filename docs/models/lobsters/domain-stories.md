# Lobsters Stories by Domain API: pricing, parameters and code examples

`lobsters/domain-stories` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Fdomain-stories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List Lobsters stories linking to a specific web domain, ordered from newest to oldest.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fdomain-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fdomain-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/domain-stories", "domain": "github.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/domain-stories', {'domain': 'github.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/domain-stories", {
  "domain": "github.com"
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
	result, err := c.Run(ctx, "lobsters/domain-stories", sandbase.Params{
		"domain": "github.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/domain-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string | yes | The source site for domain_stories, such as github.com, arxiv.org or blog.cloudflare.com; a link with https:// also works, and only its host name is used, without www..  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 25 stories per page, newest first; keep domain the…  |

## Details

This endpoint returns submissions on Lobsters that link to a designated source domain. Provide the target domain name to retrieve up to 25 stories per page, ordered newest first. Pass pagination tokens back to view additional pages of results.

### Use cases

- Track community discussions and submissions pointing to an organization's engineering blog.
- Monitor which open-source GitHub repositories appear on Lobsters over time.
- Aggregate historical community reactions and scores for articles from specific news domains.
- Analyze submission frequency for technical research papers hosted on domains like arxiv.org.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/domain-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "github.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | The source site for domain_stories, such as github.com, arxiv.org or blog.cloudflare.com; a link with https:// also works, and only its host name is used, without www.. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 25 stories per page, newest first; keep domain the same; each page counts as one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "domain_stories",
  "count": 0,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "lobsters",
  "refund": {
    "credits": 2160,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the query action executed. |
| `count` | Number of story records returned in the current response. |
| `next_page_token` | Opaque pagination token to provide as page_token in the following request, or null if no further pages exist. |
| `pagination.has_more` | Boolean flag indicating whether more results are available. |
| `pagination.page` | Sequential index number of the current results page. |
| `pagination.stop_reason` | Status explanation describing why pagination stopped. |
| `platform` | Source platform name. |

### Notes

- Provide the domain as a bare hostname like github.com or as a complete URL; leading www prefixes are ignored.
- Each page returns up to 25 stories ordered from newest to oldest.
- Pass next_page_token into page_token on subsequent calls while keeping domain unchanged to fetch the next set of stories.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/domain-stories.json`](../../../catalog/models/lobsters/domain-stories.json) · Store page: https://www.sandbase.ai/model/lobsters/domain-stories
