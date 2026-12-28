# Mastodon Account and Hashtag Search API: pricing, parameters and code examples

`mastodon/search` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fsearch#inspect)

**Price:** $0.005021 per run in this example (actual price may vary) · **Modes:** sync

Search for Mastodon accounts or hashtags matching a specific keyword on a chosen server instance.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005021 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005021)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/search", "keyword": "mastodon"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/search', {'keyword': 'mastodon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/search", {
  "keyword": "mastodon"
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
	result, err := c.Run(ctx, "mastodon/search", sandbase.Params{
		"keyword": "mastodon",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | Words to look for in account names or hashtags, up to 100 characters. Post text is not searched.  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. The search covers the accounts and hashtags that server knows.  |
| `content_type` | string |  | What to search: accounts (default) or hashtags.  |

## Details

This endpoint returns a list of Mastodon accounts or hashtags matching a search query across a specified server. Provide a keyword up to 100 characters and choose whether to search accounts or hashtags. You can also define the host instance to adjust the scope of the search.

### Use cases

- Discover relevant profiles based on topic keywords or community names.
- Locate hashtags associated with specific discussion subjects to monitor trends.
- Retrieve account handles and profile metadata for user directories.
- Find server-specific account handles across decentralized instances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "mastodon"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to look for in account names or hashtags, up to 100 characters. Post text is not searched. |
| `content_type` | string | No | What to search: accounts (default) or hashtags. |
| `instance` | string | No | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. The search covers the accounts and hashtags that server knows. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/accounts/avatars/000/013/179/original/b4ceb19c9c54ec7e.png",
      "bio": "Our mission is to connect the world through thriving online communities.\n\nThis is the primary account for the Mastodon project.\n\nFor technical software updat...",
      "follower_count": 882529,
      "handle": "@Mastodon@mastodon.social",
      "id": "13179",
      "instance": "mastodon.social",
      "name": "Mastodon",
      "platform": "mastodon",
      "type": "account",
      "url": "https://mastodon.social/@Mastodon",
      "username": "Mastodon"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of operation performed by the endpoint. |
| `count` | Total number of items returned in the response. |
| `results[].handle` | Full federated handle of the account including the instance domain. |
| `results[].username` | Local username of the account. |
| `results[].name` | Display name configured on the profile. |
| `results[].bio` | Public biography text of the account. |
| `results[].follower_count` | Number of accounts following this profile. |
| `results[].avatar_url` | Direct URL to the profile avatar image. |
| `results[].url` | Web address for the account profile page. |

### Notes

- Post text is not searched by this endpoint.
- The keyword parameter accepts search strings up to 100 characters in length.
- Results reflect only the accounts and hashtags indexed by the specified instance.
- The maximum number of items returned in a single response is 20.

### Pricing

$0.005021 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/search.json`](../../../catalog/models/mastodon/search.json) · Store page: https://www.sandbase.ai/model/mastodon/search
