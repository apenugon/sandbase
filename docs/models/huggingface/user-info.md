# Hugging Face User and Organization Profiles API: pricing, parameters and code examples

`huggingface/user-info` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hugging-face.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=huggingface%2Fuser-info#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up profile metadata and asset statistics for a Hugging Face user or organization using an account handle or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fuser-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fuser-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/user-info", "username": "deepseek-ai"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/user-info', {'username': 'deepseek-ai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("huggingface/user-info", {
  "username": "deepseek-ai"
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
	result, err := c.Run(ctx, "huggingface/user-info", sandbase.Params{
		"username": "deepseek-ai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/huggingface/user-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A user or organization name such as deepseek-ai, or a profile link such as https://huggingface.co/deepseek-ai. Other forms are rejected before any charge.  |

## Details

This API retrieves profile details and community statistics for an individual user or organization on Hugging Face. It requires a username or full profile URL as input. Output includes account verification status, avatar links, and counts for models, datasets, spaces, papers, and followers.

### Use cases

- Verify organization identity and follower metrics before integrating third-party models.
- Track repository counts across models, datasets, and spaces for machine learning teams.
- Display developer profiles and research paper counts in AI talent directories.
- Audit organization membership sizes across open-source research collectives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/user-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "deepseek-ai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A user or organization name such as deepseek-ai, or a profile link such as https://huggingface.co/deepseek-ai. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_info",
  "platform": "huggingface",
  "results": {
    "account_type": "organization",
    "avatar_url": "https://cdn-avatars.huggingface.co/v1/production/uploads/6538815d1bdb3c40db94fbfa/xMBly9PUMphrFVMxLX4kq.png",
    "collected_at": "2026-12-27T14:52:34+00:00",
    "dataset_count": 2,
    "display_name": "DeepSeek",
    "follower_count": 164509,
    "is_verified": true,
    "member_count": 38,
    "model_count": 107,
    "paper_count": 30,
    "platform": "huggingface",
    "space_count": 6,
    "url": "https://huggingface.co/deepseek-ai",
    "user_id": "652faff917096ceb6bf53f3f",
    "username": "deepseek-ai"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.account_type` | The classification of the account, such as user or organization. |
| `results.display_name` | The public name associated with the account. |
| `results.is_verified` | Whether Hugging Face has verified the account. |
| `results.follower_count` | The total number of users following this profile. |
| `results.model_count` | The number of models associated with this account. |
| `results.dataset_count` | The number of datasets associated with this account. |
| `results.space_count` | The number of Spaces hosted by this account. |
| `results.paper_count` | The number of research papers linked to this profile. |
| `results.member_count` | The number of members associated with the account when the account type is an organization. |

### Notes

- The username parameter accepts either a handle like deepseek-ai or a full URL like https://huggingface.co/deepseek-ai.
- Unrecognized URL formats or invalid identifiers are rejected.
- Organization-specific metrics like member_count apply primarily to organization account types.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/user-info.json`](../../../catalog/models/huggingface/user-info.json) · Store page: https://www.sandbase.ai/model/huggingface/user-info
