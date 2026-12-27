# Instagram Post Media ID and Shortcode API: pricing, parameters and code examples

`instagram/v1/media-id-by-url` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv1%2Fmedia-id-by-url#inspect)

**Price:** $0.001 per call · **Modes:** sync

Extract the internal numeric media ID and shortcode from an Instagram post or Reel link. Requires a full post URL as input.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v1/media-id-by-url", "url": "https://www.instagram.com/p/DhN-daVB9AG/"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v1/media-id-by-url', {'url': 'https://www.instagram.com/p/DhN-daVB9AG/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("instagram/v1/media-id-by-url", {
  "url": "https://www.instagram.com/p/DhN-daVB9AG/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "instagram/v1/media-id-by-url", sandbase.Params{
	"url": "https://www.instagram.com/p/DhN-daVB9AG/",
})
```

Same call via the path form: `POST /v1/api/instagram/v1/media-id-by-url` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Post URL  |

## Details

This endpoint resolves an Instagram post or Reel URL into its corresponding numeric media ID and shortcode identifier. It accepts standard web links containing `/p/` or `/reel/` path segments. The returned values provide the identifiers necessary for downstream endpoints that reference specific media.

### Use cases

- Translate copied post URLs into numeric media IDs for downstream data retrieval.
- Extract shortcodes from shared Instagram Reel links for content cataloging.
- Standardize multiple post URL formats into consistent database keys.
- Convert user-submitted post links into structured post identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v1/media-id-by-url" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/p/DhN-daVB9AG/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Post URL |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "media_id": "4057173539349319686",
  "shortcode": "DhN-daVB9AG",
  "status": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `media_id` | The numeric identifier associated with the Instagram post or Reel. |
| `shortcode` | The alphanumeric shortcode slug from the post or Reel link. |
| `status` | Indicates whether the URL resolution succeeded. |

### Notes

- Accepts both standard post URLs (/p/) and Reels URLs (/reel/).
- Requires a full URL string rather than an isolated shortcode.
- Does not require pagination parameters as it returns identifiers for a single link.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/v1/media-id-by-url.json`](../../../../catalog/models/instagram/v1/media-id-by-url.json) · Store page: https://www.sandbase.ai/model/instagram/v1/media-id-by-url
