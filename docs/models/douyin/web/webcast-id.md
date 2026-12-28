# Douyin Webcast ID Extractor API: pricing, parameters and code examples

`douyin/web/webcast-id` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fweb%2Fwebcast-id#inspect)

**Price:** $0.001 per call · **Modes:** sync

Resolves and returns the webcast ID from a Douyin live stream web link. Requires the stream URL as input to retrieve internal webcast identifiers.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fwebcast-id#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fwebcast-id#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/web/webcast-id", "url": "https://static.sandbase.ai/examples/590a708e-2714-4ede-aaf9-860b25b907ff/input/fd36a8df-fe90-4379-80f3-91bc83b2c4b2.bin"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/web/webcast-id', {'url': 'https://static.sandbase.ai/examples/590a708e-2714-4ede-aaf9-860b25b907ff/input/fd36a8df-fe90-4379-80f3-91bc83b2c4b2.bin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/web/webcast-id", {
  "url": "https://static.sandbase.ai/examples/590a708e-2714-4ede-aaf9-860b25b907ff/input/fd36a8df-fe90-4379-80f3-91bc83b2c4b2.bin"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "douyin/web/webcast-id", sandbase.Params{
		"url": "https://static.sandbase.ai/examples/590a708e-2714-4ede-aaf9-860b25b907ff/input/fd36a8df-fe90-4379-80f3-91bc83b2c4b2.bin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/web/webcast-id` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Url  |

## Details

Look up internal webcast identifiers directly from a Douyin stream link by supplying `url`.

### Use cases

- Extract internal webcast identifiers from standard Douyin stream URLs.
- Resolve live stream room parameters for downstream data collection.
- Verify target broadcast IDs from web links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/web/webcast-id" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://live.douyin.com/775841227732"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | — |

### Notes

- Provide a valid stream link in `url` such as standard live broadcast web addresses.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Batch Video ID Extraction](/apis/douyin/web/all-aweme-id): Extracts video IDs from a list of Douyin video URLs.
- [Douyin sec_user_ids from URLs (Batch)](/apis/douyin/web/all-sec-user-id): Extracts Douyin sec_user_id values in bulk from a list of user homepage URLs.
- [Douyin Webcast ID Extraction](/apis/douyin/web/all-webcast-id): Extracts webcast IDs from a submitted list of Douyin live room links.

---
Machine-readable: [`catalog/models/douyin/web/webcast-id.json`](../../../../catalog/models/douyin/web/webcast-id.json) · Store page: https://www.sandbase.ai/model/douyin/web/webcast-id
