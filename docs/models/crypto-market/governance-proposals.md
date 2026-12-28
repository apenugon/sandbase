# Crypto Market DAO Governance Proposals API: pricing, parameters and code examples

`crypto-market/governance-proposals` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fgovernance-proposals#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

List the latest 20 governance proposals from Snapshot, with filtering options for voting state and DAO space identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fgovernance-proposals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fgovernance-proposals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/governance-proposals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/governance-proposals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/governance-proposals", {});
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
	result, err := c.Run(ctx, "crypto-market/governance-proposals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/governance-proposals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `space` | string |  | One DAO's space on Snapshot, such as lido-snapshot.eth; leave it out for all.  |
| `state` | string |  | State of the vote: active (default), closed, pending or all.  |

## Details

This endpoint returns recent governance proposals across Snapshot communities, including choices, vote tallies, and timelines. Requests can target a specific DAO space identifier or filter by voting phase. Omitting parameters returns the latest active proposals across all tracked spaces.

### Use cases

- Track active voting rounds across decentralized autonomous organizations.
- Monitor voter participation and score totals for a specific DAO space identifier.
- Aggregate proposal timelines and options for governance intelligence dashboards.
- Review choices and final tallies on closed proposals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/governance-proposals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `space` | string | No | One DAO's space on Snapshot, such as lido-snapshot.eth; leave it out for all. |
| `state` | string | No | State of the vote: active (default), closed, pending or all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "governance_proposals",
  "count": 20,
  "platform": "crypto_market",
  "results": [
    {
      "author_address": "0xF558f944153e3472d4b7Fc9d56e5a15175dB86Aa",
      "choices": [
        "Yes, use treasury to purchase a node"
      ],
      "collected_at": "2026-12-27T18:13:46+00:00",
      "end_at": "2026-12-30T11:59:59+00:00",
      "platform": "crypto_market",
      "proposal_id": "0x76eb434d5c3128a9d7566b3379cb4b6dba34525edeb3a123af73eeb8cef8fb97",
      "rank": 1,
      "scores_total": 21,
      "space_id": "psqnft.eth",
      "space_name": "Pancake Squad Nft",
      "start_at": "2026-12-27T12:31:53+00:00",
      "state": "active",
      "title": "ZeroFI Node",
      "url": "https://snapshot.box/#/s:psqnft.eth/proposal/0x76eb434d5c3128a9d7566b3379cb4b6dba34525edeb3a123af73eeb8cef8fb97",
      "vote_count": 5
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of proposals returned in the response. |
| `results[].proposal_id` | The unique hexadecimal identifier of the proposal. |
| `results[].space_id` | The domain or ENS identifier for the DAO space on Snapshot. |
| `results[].space_name` | The display name of the DAO space. |
| `results[].title` | The title of the governance proposal. |
| `results[].choices[]` | The available voting options offered for the proposal. |
| `results[].state` | The current voting phase of the proposal, such as active, closed, or pending. |
| `results[].scores_total` | The aggregated score or voting weight cast across all choices. |
| `results[].vote_count` | The number of individual votes submitted on the proposal. |
| `results[].end_at` | The ISO 8601 timestamp marking the conclusion of the voting period. |

### Notes

- The state parameter accepts active, closed, pending, or all, with active as the default value.
- Provide an ENS domain or space identifier in the space parameter to limit results to a single organization.
- Each query returns up to 20 proposals.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/governance-proposals.json`](../../../catalog/models/crypto-market/governance-proposals.json) · Store page: https://www.sandbase.ai/model/crypto-market/governance-proposals
