# skills.sh Get Skill API: pricing, parameters and code examples

`skills-sh/get-skill` · data API · skills.sh · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/skills-sh.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=skills-sh%2Fget-skill#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Inspecting a specific agent skill's instructions, description, and CLI install command.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skills-sh/get-skill"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('skills-sh/get-skill', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("skills-sh/get-skill", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "skills-sh/get-skill", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/skills-sh/get-skill` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Skill identifier in '<source>/<skill_id>' form (for example, 'vercel-labs/agent-skills/vercel-react-best-practices').  |
| `url` | string |  | Full skills.sh URL.  |

## Details

This API retrieves full documentation, metadata, and CLI setup commands for a specific agent skill on skills.sh. Requests require either a skill identifier in `<source>/<skill_id>` format or a complete skills.sh URL.

### Use cases

- Displaying installation commands and prerequisites inside a developer tool or skill registry.
- Injecting raw skill documentation and guidelines into an agent's runtime context.
- Auditing the source repository and publisher details for an agent skill before deployment.
- Extracting documentation section headings to build a table of contents for an agent skill.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/skills-sh/get-skill" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "vercel-labs/agent-skills/vercel-react-best-practices"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Skill identifier in '<source>/<skill_id>' form (for example, 'vercel-labs/agent-skills/vercel-react-best-practices'). |
| `url` | string | No | Full skills.sh URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_text": "▣Secure Skills - Our commitment to the security of the Skills registry. Read moreSkillsTopicsOfficialAuditsDocsNavigateTopicsOfficialAuditsDocs{\"@context\":\"h...",
  "description": "React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring React/Next.js…",
  "headings": [
    "When to Apply"
  ],
  "id": "vercel-labs/agent-skills/vercel-react-best-practices",
  "install_command": "npx skills add https://github.com/vercel-labs/agent-skills --skill vercel-react-best-practices",
  "skill_id": "vercel-react-best-practices",
  "source": "vercel-labs/agent-skills",
  "title": "vercel-react-best-practices",
  "url": "https://www.skills.sh/vercel-labs/agent-skills/vercel-react-best-practices"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique skill identifier formatted as `<source>/<skill_id>`. |
| `skill_id` | The specific slug name identifying the skill within its source repository. |
| `source` | The organization or repository path that hosts the skill. |
| `title` | The display name or title of the skill. |
| `description` | A summary explaining what the skill does and when to apply it. |
| `install_command` | The exact shell command executed to install the skill via the skills CLI. |
| `content_text` | The complete extracted documentation and guideline text for the skill. |
| `headings[]` | A section heading string extracted from the skill's documentation text. |
| `url` | The canonical web URL of the skill page on skills.sh. |

### Notes

- Provide either `id` (e.g., `vercel-labs/agent-skills/vercel-react-best-practices`) or `url` to identify the skill.
- To look up skill IDs by keyword, use [skills-sh/search-skills](/apis/skills-sh/search-skills).
- To browse trending and top-ranked skills, use [skills-sh/list-leaderboard](/apis/skills-sh/list-leaderboard).
- Data comes from skills.sh and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/skills-sh/get-skill.json`](../../../catalog/models/skills-sh/get-skill.json) · Store page: https://www.sandbase.ai/model/skills-sh/get-skill
