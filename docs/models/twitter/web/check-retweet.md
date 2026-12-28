# Twitter Check retweet API: pricing, parameters and code examples

`twitter/web/check-retweet` · data API · X (Twitter) · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/x-twitter.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fweb%2Fcheck-retweet#inspect)

**Price:** $0.001 per call · **Modes:** sync

Check retweet on Twitter. Returns the platform data as structured JSON.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb%2Fcheck-retweet#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb%2Fcheck-retweet#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/web/check-retweet", "screen_name": "elonmusk", "tweet_id": "1808168603721650364"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/web/check-retweet', {'screen_name': 'elonmusk', 'tweet_id': '1808168603721650364'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/web/check-retweet", {
  "screen_name": "elonmusk",
  "tweet_id": "1808168603721650364"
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
	result, err := c.Run(ctx, "twitter/web/check-retweet", sandbase.Params{
		"screen_name": "elonmusk",
		"tweet_id": "1808168603721650364",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/web/check-retweet` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tweet_id` | string | yes | Tweet ID  |
| `screen_name` | string | yes | Screen Name  |

## Details

Check retweet on Twitter. Returns the platform data as structured JSON.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/web/check-retweet" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"screen_name": "elonmusk", "tweet_id": "1808168603721650364"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `screen_name` | string | Yes | Screen Name |
| `tweet_id` | string | Yes | Tweet ID |

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

---
Machine-readable: [`catalog/models/twitter/web/check-retweet.json`](../../../../catalog/models/twitter/web/check-retweet.json) · Store page: https://www.sandbase.ai/model/twitter/web/check-retweet
