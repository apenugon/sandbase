# Package Registry API: 12 endpoints with pricing and code examples

Call 12 Package Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`package-registry/crate-dependents`](../models/package-registry/crate-dependents.md) | List crates that depend on a specified Rust crate, sorted from most to least downloaded. Provide a crate name or crates.io URL to inspect… | from $0.014395 per run, depending on parameters |
| [`package-registry/crate-downloads`](../models/package-registry/crate-downloads.md) | Retrieve daily download counts for a specified Rust crate over the past 90 days across all versions. | from $0.001667 per run, depending on parameters |
| [`package-registry/crate-rankings`](../models/package-registry/crate-rankings.md) | List top-ranked Rust crates from crates.io by all-time downloads, recent downloads, newest releases, or recent modifications. | from $0.007188 per run, depending on parameters |
| [`package-registry/docker-image`](../models/package-registry/docker-image.md) | Look up metadata, popularity metrics, and lifecycle timestamps for a specific public Docker Hub repository using its image name or URL. | from $0.001 per run, depending on parameters |
| [`package-registry/docker-publisher`](../models/package-registry/docker-publisher.md) | List public Docker Hub container repositories for a specified user or organization name, including download counts and star metrics. | from $0.018 per run, depending on parameters |
| [`package-registry/docker-search`](../models/package-registry/docker-search.md) | Search public Docker Hub images matching a keyword query. Returns repository details including pull counts, star ratings, and official… | from $0.018 per run, depending on parameters |
| [`package-registry/docker-tags`](../models/package-registry/docker-tags.md) | List image tags, digests, and architecture metadata for a Docker Hub repository. | from $0.014395 per run, depending on parameters |
| [`package-registry/gem-versions`](../models/package-registry/gem-versions.md) | List release history, download counts, SHA-256 hashes, and license metadata for a specific Ruby gem by name. | from $0.09 per run, depending on parameters |
| [`package-registry/homebrew-rankings`](../models/package-registry/homebrew-rankings.md) | List the top installed Homebrew formulae and their installation share over a specified time window. | from $0.06 per run, depending on parameters |
| [`package-registry/package-detail`](../models/package-registry/package-detail.md) | Get metadata, dependencies, license information, and release assets for a specific software package using its registry identifier and name. | from $0.001 per run, depending on parameters |
| [`package-registry/pub-dev-search`](../models/package-registry/pub-dev-search.md) | Search for Dart and Flutter packages matching a keyword query. Returns package names, direct links, and registry rankings. | from $0.006 per run, depending on parameters |
| [`package-registry/search`](../models/package-registry/search.md) | Search software packages across registries such as crates, rubygems, hex, and open_vsx using keywords and optional category filters. | from $0.016791 per run, depending on parameters |

## Quick start

[Preview `package-registry/crate-dependents` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=package-registry%2Fcrate-dependents) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "package-registry/crate-dependents", "name": "serde"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
