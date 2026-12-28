# DeviantArt API: 8 endpoints with pricing and code examples

Call 8 DeviantArt endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`deviantart/artwork-detail`](../models/deviantart/artwork-detail.md) | Get detailed metadata, media links, artist information, and engagement counts for a DeviantArt artwork using its web address. | from $0.003605 per run, depending on parameters |
| [`deviantart/gallery`](../models/deviantart/gallery.md) | List gallery artworks from a DeviantArt profile with image URLs, metadata, and post dates using an artist username. | from $0.002084 to $0.008336 per run, depending on parameters |
| [`deviantart/popular`](../models/deviantart/popular.md) | List popular artwork and deviations from DeviantArt with optional category filtering. Returns deviation details, author metadata, and… | from $0.002084 to $0.008336 per run, depending on parameters |
| [`deviantart/profile`](../models/deviantart/profile.md) | Get public profile details for a DeviantArt artist using their username. | from $0.002084 per run, depending on parameters |
| [`deviantart/search`](../models/deviantart/search.md) | Search artwork on DeviantArt by keywords and optional medium categories. Returns matching deviation items with image links, artist… | from $0.002084 to $0.008336 per run, depending on parameters |
| [`deviantart/search-artworks`](../models/deviantart/search-artworks.md) | Search DeviantArt artworks by keyword to retrieve image links, metadata, and artist profiles. Returns up to 60 ranked results per page. | from $0.216 per run, depending on parameters |
| [`deviantart/user-gallery`](../models/deviantart/user-gallery.md) | List artwork submissions from a DeviantArt creator's public gallery using a username or profile URL. Returns up to 60 items per page… | from $0.216 per run, depending on parameters |
| [`deviantart/user-info`](../models/deviantart/user-info.md) | Look up public profile metrics and metadata for a DeviantArt creator using their username or profile URL. | from $0.003605 per run, depending on parameters |

## Quick start

[Preview `deviantart/artwork-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=deviantart%2Fartwork-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/artwork-detail", "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
