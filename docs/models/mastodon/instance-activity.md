# Mastodon Weekly Server Activity API: pricing, parameters and code examples

`mastodon/instance-activity` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Finstance-activity#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get weekly usage metrics for a specified Mastodon server, including counts for logins, posts, and new user registrations.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Finstance-activity#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Finstance-activity#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/instance-activity"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/instance-activity', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/instance-activity", {});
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
	result, err := c.Run(ctx, "mastodon/instance-activity", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/instance-activity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `instance` | string |  | Mastodon server that answers, such as mastodon.social (default) or hachyderm.io.  |

## Details

This endpoint returns weekly activity statistics for a specified Mastodon instance over the past 12 weeks. Each record provides weekly totals for logins, posts, and registrations along with the timestamp marking the start of the week. You can query any public instance domain or restrict the number of weeks returned.

### Use cases

- Track user growth trends across different Mastodon communities over time.
- Compare posting volumes between various instances to gauge platform engagement.
- Monitor server usage spikes to evaluate hosting capacity and resource needs.
- Analyze active login patterns to identify seasonal changes in community participation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/instance-activity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Mastodon server that answers, such as mastodon.social (default) or hachyderm.io. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "instance_activity",
  "count": 12,
  "platform": "mastodon",
  "results": [
    {
      "instance": "mastodon.social",
      "login_count": 53405,
      "platform": "mastodon",
      "post_count": 89270,
      "rank": 1,
      "registration_count": 1872,
      "week_start_at": "2026-12-26T16:00:59+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of weekly activity records returned. |
| `results[].instance` | The domain name of the Mastodon server. |
| `results[].week_start_at` | The timestamp indicating the beginning of the recorded week in UTC. |
| `results[].login_count` | The number of user logins recorded during the week. |
| `results[].post_count` | The total number of status posts submitted during the week. |
| `results[].registration_count` | The number of new user sign-ups completed during the week. |
| `results[].rank` | The chronological sequence number of the week within the result set. |

### Notes

- The instance parameter defaults to mastodon.social when omitted.
- The API returns a maximum of 12 weeks of historical activity.
- The limit parameter accepts an integer of 1 or greater to restrict the number of records returned.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/instance-activity.json`](../../../catalog/models/mastodon/instance-activity.json) · Store page: https://www.sandbase.ai/model/mastodon/instance-activity
