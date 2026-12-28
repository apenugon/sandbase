# Vulnerabilities Security Advisory Details API: pricing, parameters and code examples

`vulnerabilities/advisory-detail` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fadvisory-detail#inspect)

**Price:** $0.001146 per run in this example (actual price may vary) · **Modes:** sync

Get detailed security advisory records from the OSV database using an advisory identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001146 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001146)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fadvisory-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fadvisory-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/advisory-detail", "advisory_id": "GHSA-jf85-cpcp-j695"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/advisory-detail', {'advisory_id': 'GHSA-jf85-cpcp-j695'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/advisory-detail", {
  "advisory_id": "GHSA-jf85-cpcp-j695"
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
	result, err := c.Run(ctx, "vulnerabilities/advisory-detail", sandbase.Params{
		"advisory_id": "GHSA-jf85-cpcp-j695",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/advisory-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `advisory_id` | string | yes | Advisory ID in OSV, such as GHSA-jf85-cpcp-j695, PYSEC-2021-439, USN-6986-1 or CVE-2021-44228; osv.dev and github.com/advisories links also work. An advisory that does not exist returns an empty result. Chainguard and…  |

## Details

This endpoint returns vulnerability descriptions, affected packages, and remediation versions for a specified security advisory. It requires an advisory identifier such as a GHSA, CVE, USN, or direct OSV URL. Queries for missing or unrecognized identifiers return an empty result.

### Use cases

- Audit software dependency manifests to verify whether reported vulnerabilities impact specific library versions.
- Retrieve fixed version numbers to guide automated dependency remediation workflows.
- Cross-reference CVE entries with ecosystem-specific identifiers like GHSA and PYSEC.
- Display severity scores and vulnerability summaries inside internal developer security dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/advisory-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advisory_id": "GHSA-jf85-cpcp-j695"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | Yes | Advisory ID in OSV, such as GHSA-jf85-cpcp-j695, PYSEC-2021-439, USN-6986-1 or CVE-2021-44228; osv.dev and github.com/advisories links also work. An advisory that does not exist returns an empty result. Chainguard and Wolfi advisories are not available. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "advisory_detail",
  "platform": "vulnerabilities",
  "results": {
    "advisory_id": "GHSA-jf85-cpcp-j695",
    "affected_packages": [
      {
        "ecosystem": "npm",
        "fixed": [
          "4.17.12"
        ],
        "introduced": [
          "0"
        ],
        "package_name": "lodash",
        "purl": "pkg:npm/lodash",
        "versions_count": 0
      }
    ],
    "aliases": [
      "CVE-2019-10744"
    ],
    "attribution": "Open-source vulnerability data from OSV.dev (https://osv.dev); Chainguard and Wolfi commercial-restricted advisories are excluded.",
    "collected_at": "2026-12-27T14:59:20+00:00",
    "details": "Versions of `lodash` before 4.17.12 are vulnerable to Prototype Pollution.  The function `defaultsDeep` allows a malicious user to modify the prototype of `O...",
    "license": "OSV-Multi-Open-Source",
    "platform": "vulnerabilities",
    "published_at": "2019-07-10T19:45:23+00:00",
    "references": [
      "https://nvd.nist.gov/vuln/detail/CVE-2019-10744"
    ],
    "severities": [
      {
        "type": "CVSS_V3",
        "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H"
      }
    ],
    "source": "osv",
    "summary": "Prototype Pollution in lodash",
    "updated_at": "2026-09-10T03:47:55.238868+00:00",
    "url": "https://osv.dev/vulnerability/GHSA-jf85-cpcp-j695"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.advisory_id` | Unique identifier of the vulnerability advisory. |
| `results.summary` | Brief summary describing the security flaw. |
| `results.details` | Full text explanation of the vulnerability and its operational impact. |
| `results.affected_packages[].package_name` | Name of the software package impacted by the vulnerability. |
| `results.affected_packages[].ecosystem` | Package registry or language ecosystem associated with the affected package. |
| `results.affected_packages[].fixed[]` | Package versions that contain a fix for the vulnerability. |
| `results.aliases[]` | Alternative vulnerability identifiers such as CVE or vendor-specific IDs. |
| `results.severities[].vector` | CVSS vector string defining the severity metrics of the issue. |
| `results.references[]` | External web links to advisories, pull requests, and errata. |

### Notes

- Accepts standard identifier strings such as GHSA-jf85-cpcp-j695 or full URLs from osv.dev and github.com/advisories.
- Non-existent advisory identifiers return an empty result without throwing an error.
- Advisories from Chainguard and Wolfi are excluded from the dataset.

### Pricing

$0.001146 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/advisory-detail.json`](../../../catalog/models/vulnerabilities/advisory-detail.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/advisory-detail
