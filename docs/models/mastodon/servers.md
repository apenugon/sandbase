# Mastodon Server Directory API: pricing, parameters and code examples

`mastodon/servers` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fservers#inspect)

**Price:** from $0.012605 per run, depending on parameters · **Modes:** sync

List Mastodon instances listed in the project directory filtered by category, language, or search terms.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012605)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/servers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/servers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("mastodon/servers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "mastodon/servers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/mastodon/servers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Words in the server's domain or description; leave it out for all.  |
| `category` | string |  | Only servers of one kind, such as tech, art, regional or games; leave it out for all.  |
| `language` | string |  | Only servers in one language, a two-letter code such as en, de or ja; leave it out for all.  |

## Details

This endpoint returns public Mastodon servers along with metrics such as total user count, weekly active users, and registration requirements. You can filter instances using keywords, content categories, or two-letter language codes, or retrieve the general list by submitting an empty request.

### Use cases

- Find active Mastodon communities focused on specific topics like gaming or technology.
- Identify regional servers supporting a designated language.
- Compare activity levels and user counts across public instances.
- Filter instances based on whether new account sign-ups require moderator approval.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/servers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only servers of one kind, such as tech, art, regional or games; leave it out for all. |
| `keyword` | string | No | Words in the server's domain or description; leave it out for all. |
| `language` | string | No | Only servers in one language, a two-letter code such as en, de or ja; leave it out for all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "servers",
  "count": 96,
  "platform": "mastodon",
  "results": [
    {
      "categories": [
        "general"
      ],
      "category": "general",
      "description": "The original server of Mastodon, operated by Mastodon GmbH for the common good.",
      "domain": "mastodon.social",
      "is_approval_required": false,
      "language": "en",
      "languages": [
        "en"
      ],
      "platform": "mastodon",
      "rank": 1,
      "thumbnail_url": "https://proxy.joinmastodon.org/de816a7e564f2dfeca7582c83a7ad365a6a7d210/68747470733a2f2f66696c65732e6d6173746f646f6e2e736f6369616c2f736974655f75706c6f6164732...",
      "user_count": 921100,
      "version": "5.0.4",
      "weekly_active_user_count": 306587
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of servers returned in the response. |
| `results[].domain` | The domain name of the Mastodon instance. |
| `results[].description` | A summary describing the instance and its community focus. |
| `results[].category` | The primary category assigned to the instance. |
| `results[].language` | The primary two-letter language code used on the instance. |
| `results[].is_approval_required` | Indicates whether new accounts require moderator review before joining. |
| `results[].user_count` | Total number of registered accounts on the instance. |
| `results[].weekly_active_user_count` | Number of unique accounts active on the instance over the previous seven days. |
| `results[].version` | The release version of the Mastodon software running on the server. |

### Notes

- Omit all parameters to retrieve the default directory listing.
- Language filters require a two-letter code such as en, de, or ja.
- Category filters accept standard directory classifications such as tech, art, regional, or games.

### Pricing

$0.012605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/servers.json`](../../../catalog/models/mastodon/servers.json) · Store page: https://www.sandbase.ai/model/mastodon/servers
