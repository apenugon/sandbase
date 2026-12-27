# Twitter Post Replies API: pricing, parameters and code examples

`twitter/web-v2/post-comments` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/twitter.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fweb-v2%2Fpost-comments#inspect)

**Price:** $0.02 per call · **Modes:** sync

Retrieve the threaded reply conversation for a specific post, ranked by relevance. Requires a post ID and supports cursor-based pagination.

## Pricing

- **$0.02 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/web-v2/post-comments", "tweet_id": "1808168603721650364"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/web-v2/post-comments', {'tweet_id': '1808168603721650364'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("twitter/web-v2/post-comments", {
  "tweet_id": "1808168603721650364"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "twitter/web-v2/post-comments", sandbase.Params{
	"tweet_id": "1808168603721650364",
})
```

Same call via the path form: `POST /v1/api/twitter/web-v2/post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor  |
| `tweet_id` | string | yes | Tweet ID  |

## Details

This endpoint returns the full conversation thread and replies associated with a specific post on Twitter. It requires the unique post ID to locate the conversation. An optional cursor string allows navigation through subsequent pages of comments.

### Use cases

- Analyze public sentiment and community feedback on a specific post.
- Extract audience comments for social media engagement tracking.
- Monitor discussion threads for brand mentions and customer service inquiries.
- Gather discussion datasets for natural language processing and topic modeling.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/web-v2/post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tweet_id": "1808168603721650364"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tweet_id` | string | Yes | Tweet ID |
| `cursor` | string | No | Cursor |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "threaded_conversation_with_injections_v2": {
      "instructions": [
        {
          "type": "TimelineClearCache"
        }
      ],
      "metadata": {
        "scribeConfig": {
          "page": "ranked_replies"
        }
      }
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.threaded_conversation_with_injections_v2.instructions[]` | Timeline instruction objects that contain entry items and conversation threads. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.legacy.conversation_id_str` | Identifier of the root post that anchors the conversation thread. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.legacy.created_at` | Timestamp indicating when the post or reply was added. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.core.user_results.result.core.name` | Display name of the user who made the comment or tweet. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.core.user_results.result.core.screen_name` | Handle of the user who made the comment or tweet. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.legacy.bookmark_count` | Total number of times the post has been bookmarked. |
| `data.threaded_conversation_with_injections_v2.instructions[].entries[].content.itemContent.tweet_results.result.legacy.entities.media[].media_url_https` | Direct HTTPS link to an image or video asset attached to the post. |

### Notes

- Pass tweet_id as a string containing the numeric identifier of the post.
- Supply the bottom cursor string from the previous page into the cursor parameter to paginate through additional replies.
- Replies return ranked by relevance rather than strict chronological order.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/web-v2/post-comments.json`](../../../../catalog/models/twitter/web-v2/post-comments.json) · Store page: https://www.sandbase.ai/model/twitter/web-v2/post-comments
