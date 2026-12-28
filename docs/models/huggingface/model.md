# Hugging Face Model API: pricing, parameters and code examples

`huggingface/model` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hugging-face.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=huggingface%2Fmodel#inspect)

**Price:** about $0.01 per call · **Modes:** sync

One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score, gating, tags, languages, base models, training datasets, file list, safetensors…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fmodel#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=huggingface%2Fmodel#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/model", "repo_id": "google-bert/bert-base-uncased"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/model', {'repo_id': 'google-bert/bert-base-uncased'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("huggingface/model", {
  "repo_id": "google-bert/bert-base-uncased"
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
	result, err := c.Run(ctx, "huggingface/model", sandbase.Params{
		"repo_id": "google-bert/bert-base-uncased",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/huggingface/model` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Alias of repo_id.  |
| `url` | string |  | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve suffix is ignored except as a card revision.  |
| `name` | string |  | Alias of repo_id.  |
| `repo` | string |  | Alias of repo_id.  |
| `model` | string |  | Alias of repo_id: a model id or a huggingface.co model URL.  |
| `repo_id` | string |  | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass…  |
| `model_id` | string |  | Alias of repo_id.  |

## Details

This API retrieves metadata, file manifests, and usage metrics for a specific Hugging Face model repository. It accepts a repository identifier or a model URL using the repo_id parameter or one of its aliases. The returned data includes licensing details, parameter counts, pipeline tags, download counts, and inference provider availability.

### Use cases

- Verify model licensing, gating restrictions, and privacy status before integrating weights into a pipeline.
- Inspect safetensors parameter counts and data types to plan GPU memory requirements for inference.
- Monitor 30-day download counts, likes, and trending scores to track model adoption.
- Retrieve the canonical pipeline tag and supported inference providers to automate model serving workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/model" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repo_id": "google-bert/bert-base-uncased"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Alias of repo_id. |
| `model` | string | No | Alias of repo_id: a model id or a huggingface.co model URL. |
| `model_id` | string | No | Alias of repo_id. |
| `name` | string | No | Alias of repo_id. |
| `repo` | string | No | Alias of repo_id. |
| `repo_id` | string | No | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass any one; when several are set they must name the same repository. |
| `url` | string | No | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve suffix is ignored except as a card revision. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "architectures": [
    "BertForMaskedLM"
  ],
  "author": "google-bert",
  "base_models": [],
  "card_data": {
    "datasets": [
      "bookcorpus"
    ],
    "language": "en",
    "license": "apache-2.0",
    "tags": [
      "exbert"
    ]
  },
  "created_at": "2022-03-02T23:29:04.000Z",
  "datasets": [
    "bookcorpus"
  ],
  "disabled": false,
  "downloads_30d": 29376466,
  "downloads_all_time": 3326625974,
  "file_count": 16,
  "files": [
    ".gitattributes"
  ],
  "gated": false,
  "gated_mode": null,
  "id": "google-bert/bert-base-uncased",
  "inference_providers": [
    {
      "provider": "hf-inference",
      "provider_model_id": "google-bert/bert-base-uncased",
      "status": "live",
      "task": "fill-mask"
    }
  ],
  "languages": [
    "en"
  ],
  "last_modified": "2024-02-19T11:06:12.000Z",
  "library_name": "transformers",
  "license": "apache-2.0",
  "license_link": null,
  "license_name": null,
  "licenses": [
    "apache-2.0"
  ],
  "likes": 2847,
  "model_type": "bert",
  "observed_at_ms": 1797262646592,
  "pipeline_tag": "fill-mask",
  "private": false,
  "requested_repo_id": "google-bert/bert-base-uncased",
  "safetensors": {
    "parameters_by_dtype": {
      "F32": 110106428
    },
    "total_parameters": 110106428
  },
  "sha": "86b5e0934494bd15c9632b12f734a8a67f723594",
  "source_url": "https://huggingface.co/google-bert/bert-base-uncased",
  "tags": [
    "transformers"
  ],
  "transformers_info": {
    "auto_model": "AutoModelForMaskedLM",
    "pipeline_tag": "fill-mask",
    "processor": "AutoTokenizer"
  },
  "trending_score": 4,
  "url": "https://huggingface.co/google-bert/bert-base-uncased",
  "used_storage_bytes": 6722260570
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The canonical repository identifier, formatted as owner/name or a legacy model name. |
| `pipeline_tag` | The primary machine learning task associated with the model, such as fill-mask. |
| `downloads_30d` | The total number of file downloads recorded over the preceding 30 days. |
| `downloads_all_time` | The cumulative count of all downloads since the repository was created. |
| `safetensors.total_parameters` | The total number of model parameters declared in the safetensors metadata. |
| `safetensors.parameters_by_dtype` | A mapping of parameter counts grouped by data type, such as F32. |
| `used_storage_bytes` | The total storage volume consumed by repository files, measured in bytes. |
| `inference_providers[].status` | The operational availability status of a hosted inference provider, such as live. |
| `files[]` | A list of file paths present in the root of the repository. |

### Notes

- The target repository can be supplied via repo_id or any of its aliases: id, model, model_id, name, repo, or url.
- Input values can be an owner/name path, a legacy root name, or a full huggingface.co repository URL.
- URL suffixes pointing to /tree, /blob, or /resolve paths are trimmed automatically and used only for card revision targeting.
- To discover or query multiple repositories at once, use the [huggingface/models](/apis/huggingface/models) API.
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/model.json`](../../../catalog/models/huggingface/model.json) · Store page: https://www.sandbase.ai/model/huggingface/model
