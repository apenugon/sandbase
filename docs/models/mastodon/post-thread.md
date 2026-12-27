# Mastodon Post Thread and Replies API: pricing, parameters and code examples

`mastodon/post-thread` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fpost-thread#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Fetch a specific Mastodon post along with its entire conversation context, including parent posts and reply threads. Provide a post ID with a server domain, or input a direct post URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/post-thread", "post_id": "117711464952153091"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/post-thread', {'post_id': '117711464952153091'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mastodon/post-thread", {
  "post_id": "117711464952153091"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mastodon/post-thread", sandbase.Params{
	"post_id": "117711464952153091",
})
```

Same call via the path form: `POST /v1/api/mastodon/post-thread` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The post's numeric ID, or its link such as https://mastodon.social/@Mastodon/117711464952153091. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no…  |
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org.  |

## Details

This endpoint retrieves a target Mastodon post alongside its thread history. It outputs parent posts in the ancestor list, the requested post metadata, and subsequent replies in the descendants list. You can query using a numeric post ID paired with its host instance, or directly provide the post URL.

### Use cases

- Archive entire public discussion threads surrounding a specific Mastodon post.
- Monitor user sentiment and community feedback across replies to official announcements.
- Extract conversational context and parent exchanges leading up to a specific status.
- Display structured social media discussions and comment trees within external dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/post-thread" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_thread",
  "platform": "mastodon",
  "results": {
    "ancestors": [],
    "author_avatar_url": "https://files.mastodon.social/accounts/avatars/000/013/179/original/b4ceb19c9c54ec7e.png",
    "author_id": "13179",
    "author_name": "Mastodon",
    "author_url": "https://mastodon.social/@Mastodon",
    "author_username": "Mastodon",
    "comment_count": 32,
    "descendants": [
      {
        "author_avatar_url": "https://files.mastodon.social/accounts/avatars/000/013/179/original/b4ceb19c9c54ec7e.png",
        "author_id": "13179",
        "author_name": "Mastodon",
        "author_url": "https://mastodon.social/@Mastodon",
        "author_username": "Mastodon",
        "comment_count": 3,
        "hashtags": [],
        "id": "117711469137782691",
        "instance": "mastodon.social",
        "is_nsfw": false,
        "is_reblog": false,
        "is_reply": true,
        "language": "en",
        "like_count": 164,
        "platform": "mastodon",
        "posted_at": "2026-12-01T14:14:37+00:00",
        "quote_count": 2,
        "reblog_count": 82,
        "reply_to_id": "117711464952153091",
        "text": "Here is the link to the statement: https://socialwebfoundation.org/wp-content/uploads/2026/11/Fediverse-Statement-on-KIDS-Act_final.pdf",
        "url": "https://mastodon.social/@Mastodon/117711469137782691",
        "visibility": "public"
      }
    ],
    "hashtags": [],
    "id": "117711464952153091",
    "instance": "mastodon.social",
    "is_nsfw": false,
    "is_reblog": false,
    "is_reply": false,
    "language": "en",
    "like_count": 1186,
    "mentions": [
      {
        "acct": "EUCommission@ec.social-network.europa.eu",
        "id": "112451713680179619",
        "url": "https://ec.social-network.europa.eu/@EUCommission"
      }
    ],
    "platform": "mastodon",
    "posted_at": "2026-12-01T14:13:33+00:00",
    "quote_count": 17,
    "reblog_count": 1082,
    "text": "The @EUCommission has proposed the KIDS Act, a law meant to protect young people from harmful social media platforms. In practice it will fall short of that ...",
    "url": "https://mastodon.social/@Mastodon/117711464952153091",
    "visibility": "public"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique identifier of the queried post on the host server. |
| `results.text` | The plain content of the queried post. |
| `results.ancestors` | The list of parent posts that preceded the queried status in the conversation chain. |
| `results.descendants` | The list of all direct and indirect replies following the queried status. |
| `results.descendants[].reply_to_id` | The identifier of the specific post that the reply responds to. |
| `results.descendants[].author_username` | The username or federated handle of the reply author. |
| `results.like_count` | The total number of favorites received by the main post. |
| `results.mentions[].url` | The profile link for an account tagged in the post. |

### Notes

- Pass a full URL to 'post_id' to omit the 'instance' parameter.
- When supplying a numeric ID to 'post_id', define the originating server in 'instance' because post IDs differ across instances.
- The 'ancestors' array will return empty if the queried post is the root of the thread.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/post-thread.json`](../../../catalog/models/mastodon/post-thread.json) · Store page: https://www.sandbase.ai/model/mastodon/post-thread
