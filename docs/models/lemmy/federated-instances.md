# Lemmy Federated Servers API: pricing, parameters and code examples

`lemmy/federated-instances` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Ffederated-instances#inspect)

**Price:** from $0.012605 per run, depending on parameters · **Modes:** sync

List the servers that a Lemmy instance links to or blocks, with filtering options for domain keywords.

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
  -d '{"model": "lemmy/federated-instances"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/federated-instances', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("lemmy/federated-instances", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "lemmy/federated-instances", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/lemmy/federated-instances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Part of a server's domain, such as mastodon; leave it out for all.  |
| `section` | string |  | Which list: linked (default, servers it exchanges posts with) or blocked.  |
| `instance` | string |  | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too.  |

## Details

This endpoint returns federated servers associated with a chosen Lemmy instance, detailing their connection status, software type, and release version. It accepts filters for linked or blocked domains and can narrow results using a domain keyword. Queries target lemmy.zip by default.

### Use cases

- Audit the domain blocklist of a Lemmy community for moderation analysis.
- Map out Fediverse network connections between Lemmy and remote instances.
- Search for specific Mastodon or Lemmy domains federated with a target server.
- Track the software types and versions running across linked Fediverse instances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/federated-instances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too. |
| `keyword` | string | No | Part of a server's domain, such as mastodon; leave it out for all. |
| `section` | string | No | Which list: linked (default, servers it exchanges posts with) or blocked. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "federated_instances",
  "count": 300,
  "platform": "lemmy",
  "results": [
    {
      "created_at": "2025-06-11T13:06:43+00:00",
      "domain": "bandwagon.fm",
      "id": "6875",
      "instance": "lemmy.zip",
      "platform": "lemmy",
      "rank": 1,
      "section": "linked",
      "software": "emissary",
      "updated_at": "2026-12-27T00:03:09+00:00",
      "version": "0.9.0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of server records returned in the response. |
| `results[].id` | Unique identifier assigned to the federation record. |
| `results[].domain` | Domain name of the federated server. |
| `results[].instance` | Host server providing the federation list. |
| `results[].rank` | Position index of the domain in the result list. |
| `results[].section` | Federation category indicating whether the server is linked or blocked. |
| `results[].software` | Application running on the remote domain, such as Mastodon or Emissary. |
| `results[].version` | Software release version reported by the remote domain. |
| `results[].created_at` | Timestamp marking when the federation record was first logged. |

### Notes

- Each call returns up to 300 servers.
- The section parameter accepts either linked or blocked.
- Leaving the keyword parameter blank returns all domains in the selected section.
- Certain servers like lemmy.world block direct querying, so queries default to lemmy.zip.

### Pricing

$0.012605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/federated-instances.json`](../../../catalog/models/lemmy/federated-instances.json) · Store page: https://www.sandbase.ai/model/lemmy/federated-instances
