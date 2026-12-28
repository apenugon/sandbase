# Mastodon Post Edit History API: pricing, parameters and code examples

`mastodon/post-edits` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fpost-edits#inspect)

**Price:** $0.005021 per run in this example (actual price may vary) · **Modes:** sync

Get the complete revision history for a Mastodon post, ordered from oldest to newest version. Accepts a numeric post ID or a direct post URL along with the server instance domain.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005021 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005021)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fpost-edits#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fpost-edits#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/post-edits", "post_id": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/post-edits', {'post_id': '117711464952153091'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/post-edits", {
  "post_id": "117711464952153091"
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
	result, err := c.Run(ctx, "mastodon/post-edits", sandbase.Params{
		"post_id": "117711464952153091",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/post-edits` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `post_id` | string | yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no…  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org.  |

## Details

This endpoint retrieves every revision of a specific post in chronological order, with unedited posts returning a single record. It requires a post identifier, provided either as a full URL or as a numeric ID paired with its originating instance domain. You can optionally restrict the maximum number of returned versions using a limit parameter.

### Use cases

- Track changes made to public announcements or statements over time.
- Verify whether a specific post contains original or modified wording.
- Audit historical versions of posts for research and fact-checking.
- Archive text revisions and attachment counts across federated servers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/post-edits" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "117711464952153091"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance. |
| `instance` | string | No | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_edits",
  "count": 1,
  "platform": "mastodon",
  "results": [
    {
      "author_name": "Mastodon",
      "author_username": "Mastodon",
      "id": "mdrev_39ff96d2bf5dc56d",
      "instance": "mastodon.social",
      "is_nsfw": false,
      "media_count": 0,
      "platform": "mastodon",
      "post_id": "117711464952153091",
      "posted_at": "2026-12-01T14:13:33+00:00",
      "text": "The @EUCommission@ec.social-network.europa.eu has proposed the KIDS Act, a law meant to protect young people from harmful social media platforms. In practice..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of revision entries returned in the response. |
| `results[].id` | Unique identifier for this specific revision. |
| `results[].post_id` | Identifier of the post on the specified instance. |
| `results[].author_username` | Username handle of the account that authored the post. |
| `results[].instance` | Domain of the Mastodon server hosting the post. |
| `results[].is_nsfw` | True if the revision marked the content as sensitive, otherwise false. |
| `results[].media_count` | Number of media attachments included in this revision. |
| `results[].posted_at` | Timestamp in ISO 8601 format indicating when this revision appeared. |
| `results[].text` | Text content of the post at this revision point. |

### Notes

- When providing a numeric post ID, specify the instance it belongs to, because post IDs vary between Mastodon servers.
- Passing a full post link as post_id automatically extracts the server and post ID, making the instance parameter unnecessary.
- The limit parameter accepts positive integers (>= 1) and only truncates the returned list to that count.

### Pricing

$0.005021 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/post-edits.json`](../../../catalog/models/mastodon/post-edits.json) · Store page: https://www.sandbase.ai/model/mastodon/post-edits
