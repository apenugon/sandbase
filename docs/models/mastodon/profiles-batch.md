# Mastodon Bulk Profiles by ID API: pricing, parameters and code examples

`mastodon/profiles-batch` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fprofiles-batch#inspect)

**Price:** $0.005021 per run in this example (actual price may vary) · **Modes:** sync

Look up full profile details for up to 20 accounts on a given Mastodon server using their account IDs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005021 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005021)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fprofiles-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fprofiles-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/profiles-batch", "account_ids": "1,13179"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/profiles-batch', {'account_ids': '1,13179'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/profiles-batch", {
  "account_ids": "1,13179"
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
	result, err := c.Run(ctx, "mastodon/profiles-batch", sandbase.Params{
		"account_ids": "1,13179",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/profiles-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `instance` | string |  | Mastodon server the account IDs belong to, such as mastodon.social (default). IDs differ between servers.  |
| `account_ids` | string | yes | 1 to 20 numeric account IDs, as an array or separated by commas; followers and search rows return them as id.  |

## Details

This endpoint retrieves account details, follower totals, activity timestamps, and custom profile fields for multiple accounts in one request. It requires a list of numeric account IDs and accepts an optional instance domain name.

### Use cases

- Retrieve profile summaries and follower numbers for user IDs returned by search or follower endpoints.
- Verify custom link fields and external URLs listed on multiple accounts.
- Inspect recent activity dates and post volumes across a batch of community profiles.
- Gather avatar and banner image links to render member lists in an application.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/profiles-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"account_ids": "1,13179"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account_ids` | string | Yes | 1 to 20 numeric account IDs, as an array or separated by commas; followers and search rows return them as id. |
| `instance` | string | No | Mastodon server the account IDs belong to, such as mastodon.social (default). IDs differ between servers. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profiles_batch",
  "count": 2,
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/accounts/avatars/000/000/001/original/6b2384b33799a0dd.png",
      "banner_url": "https://files.mastodon.social/accounts/headers/000/000/001/original/d13e4417706a5fec.jpg",
      "bio": "Executive Strategy & Product Advisor of @Mastodon. Film photography, prog metal, Dota 2. Likes all things analog. Luddite.",
      "created_at": "2016-03-16T00:00:00+00:00",
      "display_name": "Eugen Rochko",
      "follower_count": 382476,
      "following_count": 771,
      "handle": "@Gargron@mastodon.social",
      "id": "1",
      "instance": "mastodon.social",
      "is_bot": false,
      "is_discoverable": true,
      "is_locked": false,
      "last_post_at": "2026-12-27T00:00:00+00:00",
      "platform": "mastodon",
      "post_count": 83183,
      "profile_fields": [
        {
          "name": "GitHub",
          "value": "https://github.com/Gargron",
          "verified_at": "2023-02-07T23:24:40+00:00"
        }
      ],
      "url": "https://mastodon.social/@Gargron",
      "username": "Gargron"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The numeric identifier assigned to the account on the target server. |
| `results[].handle` | The full user handle including the username and server domain. |
| `results[].bio` | The profile biography or self-description text. |
| `results[].follower_count` | The total number of followers for the account. |
| `results[].following_count` | The total number of accounts followed by this user. |
| `results[].post_count` | The total number of posts made by the account. |
| `results[].last_post_at` | The ISO 8601 timestamp of the user's most recent post. |
| `results[].profile_fields[].name` | The label of a custom profile metadata field. |
| `results[].profile_fields[].value` | The value or link of a custom profile metadata field. |

### Notes

- Provide between 1 and 20 numeric account IDs as a comma-separated string or array.
- Account IDs are local to each server; provide the matching instance parameter if the accounts are not on mastodon.social.
- The limit parameter caps the number of records returned in the response array.

### Pricing

$0.005021 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/profiles-batch.json`](../../../catalog/models/mastodon/profiles-batch.json) · Store page: https://www.sandbase.ai/model/mastodon/profiles-batch
