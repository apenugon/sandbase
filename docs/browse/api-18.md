# SandBase data APIs · `nextdoor/business` to `particle/entities-types`

Page 18 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-17.md) · [Next page](api-19.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`nextdoor/business`](../models/nextdoor/business.md) | ~0.00242 | sync | Fetch one Nextdoor business page by its slug, with phone, email, website, and street address. |
| [`nextdoor/directory`](../models/nextdoor/directory.md) | examples: 0.002084–0.004168 | sync | List public directory entries including neighborhoods and areas from a specified Nextdoor city or directory URL. |
| [`nextdoor/search`](../models/nextdoor/search.md) | ~0.0648 | sync | Search local businesses on Nextdoor by city and category to retrieve contact details, physical addresses, and profile… |
| [`nike/availability`](../models/nike/availability.md) | ~0.01 | sync | Stock bands per size for one style/color or a product family; no exact inventory counts. |
| [`nike/product`](../models/nike/product.md) | ~0.01 | sync | One known style/color or a nike.com/t/ product URL. |
| [`nike/review-summary`](../models/nike/review-summary.md) | ~0.01 | sync | Rating histogram and fit/comfort summary for a style; cheaper than paging reviews. |
| [`nike/reviews`](../models/nike/reviews.md) | ~0.01 | sync | One page of recent public reviews; use review_summary for the histogram, review_photos for images. |
| [`nike/search`](../models/nike/search.md) | ~0.01 | sync | Search Nike US products with query or browse path. |
| [`nike/suggestions`](../models/nike/suggestions.md) | ~0.01 | sync | Autocomplete or popular searches; call before search when the query is uncertain. |
| [`nodeseek/category-posts`](../models/nodeseek/category-posts.md) | example: 0.001188 | sync | List posts from a specific NodeSeek category using its category slug or identifier. |
| [`nodeseek/comments`](../models/nodeseek/comments.md) | example: 0.001188 | sync | List replies from a NodeSeek post in chronological floor order using a post URL or post ID. |
| [`nodeseek/latest-posts`](../models/nodeseek/latest-posts.md) | examples: 0.001188–0.00594 | sync | List the newest posts across NodeSeek in reverse chronological order with optional pagination. Each entry includes… |
| [`nodeseek/post-detail`](../models/nodeseek/post-detail.md) | example: 0.001188 | sync | Get detailed metadata and the full body text of a NodeSeek discussion thread using its URL or numerical ID. |
| [`nodeseek/profile`](../models/nodeseek/profile.md) | example: 0.009 | sync | Look up public profile metrics and account attributes for a NodeSeek user using their user identifier or space link. |
| [`npm/get-download-range`](../models/npm/get-download-range.md) | ~0.01 | sync | Chart or trend a package's downloads day by day; periods up to 18 months per request. |
| [`npm/get-downloads`](../models/npm/get-downloads.md) | ~0.01 | sync | Compare popularity of a few packages or get the weekly/monthly/yearly download total of one; use `get_download_range`… |
| [`npm/get-package`](../models/npm/get-package.md) | ~0.01 | sync | Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which… |
| [`npm/get-package-version`](../models/npm/get-package-version.md) | ~0.01 | sync | Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and… |
| [`npm/get-version-downloads`](../models/npm/get-version-downloads.md) | ~0.01 | sync | See which versions of a package are actually installed this week (major-version adoption, whether a deprecated line is… |
| [`npm/list-dependents`](../models/npm/list-dependents.md) | ~0.01 | sync | Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages`… |
| [`npm/list-owner-packages`](../models/npm/list-owner-packages.md) | ~0.01 | sync | List everything a maintainer or an organization posts; provide exactly one of `user` or `org`. |
| [`npm/search-packages`](../models/npm/search-packages.md) | ~0.01 | sync | Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250… |
| [`npm/suggest-packages`](../models/npm/suggest-packages.md) | ~0.01 | sync | Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages. |
| [`nvd/cve`](../models/nvd/cve.md) | ~0.01 | sync | You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected… |
| [`nvd/recent`](../models/nvd/recent.md) | ~0.01 | sync | Monitoring: what NVD published or changed recently, e.g. |
| [`nvd/search`](../models/nvd/search.md) | ~0.01 | sync | Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are… |
| [`odysee/category-videos`](../models/odysee/category-videos.md) | example: 0.018 | sync | List featured videos from Odysee channels organized by category and language. |
| [`odysee/channel-search`](../models/odysee/channel-search.md) | example: 0.018 | sync | Search Odysee channels matching a keyword to retrieve channel profiles, follower counts, and descriptions. Each query… |
| [`odysee/comments`](../models/odysee/comments.md) | example: 0.045 | sync | List comments and thread replies for an Odysee video using its unique video identifier. |
| [`odysee/livestreams`](../models/odysee/livestreams.md) | example: 0.018 | sync | List active live streams on Odysee sorted by current viewer count in descending order. Takes an optional page token to… |
| [`odysee/playlists`](../models/odysee/playlists.md) | example: 0.011749 | sync | List video playlists on Odysee filtered by channel username or topic tag, with support for trending, newest, and… |
| [`odysee/related-videos`](../models/odysee/related-videos.md) | example: 0.027 | sync | Get a list of up to 30 videos related to a target video using its ID and title. Results include video metadata,… |
| [`odysee/search`](../models/odysee/search.md) | examples: 0.002084–0.006252 | sync | Search for videos on Odysee by keyword and retrieve metadata including channel details, durations, and view counts. |
| [`odysee/superchats`](../models/odysee/superchats.md) | example: 0.018 | sync | List tip-backed comments and hyperchats for an Odysee video using its video identifier. Returns comment text, author… |
| [`odysee/tag`](../models/odysee/tag.md) | examples: 0.002084–0.02084 | sync | List content posts matching a specified tag from Odysee. Accepts a tag name with optional sort and pagination… |
| [`odysee/trending`](../models/odysee/trending.md) | examples: 0.002084–0.006252 | sync | List currently trending videos on Odysee along with titles, channel information, durations, and tags. |
| [`odysee/user-live`](../models/odysee/user-live.md) | example: 0.001 | sync | Check whether an Odysee channel is currently broadcasting live using its handle, URL, or channel ID. Returns playback… |
| [`odysee/user-posts`](../models/odysee/user-posts.md) | examples: 0.048–0.48 | sync | List content posts from a specified Odysee channel identifier. Returns item details such as video titles, view… |
| [`odysee/video`](../models/odysee/video.md) | example: 0.001 | sync | Look up metadata and channel information for a single Odysee video using its web link or LBRY address. |
| [`odysee/video-stream`](../models/odysee/video-stream.md) | example: 0.001 | sync | Get the direct media stream URL for an Odysee video using its web link or LBRY URI. |
| [`ofac/entity`](../models/ofac/entity.md) | ~0.01 | sync | You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record… |
| [`ofac/publications`](../models/ofac/publications.md) | ~0.01 | sync | Track when OFAC published list changes, or find the publication id of a change to fetch its delta. |
| [`ofac/record`](../models/ofac/record.md) | ~0.01 | sync | You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool… |
| [`ofac/records-changes`](../models/ofac/records-changes.md) | ~0.01 | sync | Apply OFAC's own change history publication by publication instead of diffing snapshots. |
| [`ofac/records-list`](../models/ofac/records-list.md) | ~0.01 | sync | Collect the whole SDN or Consolidated list record by record. |
| [`ofac/reference-lists`](../models/ofac/reference-lists.md) | ~0.01 | sync | Before filtering by program, or to map a program code or list name seen in a record. |
| [`ofac/search`](../models/ofac/search.md) | ~0.01 | sync | Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program /… |
| [`ofac/source-status`](../models/ofac/source-status.md) | ~0.01 | sync | Before `records_list` or `records_changes`, to decide whether the list moved (compare publication_id / sha256 with the… |
| [`olx/product-detail`](../models/olx/product-detail.md) | example: 0.001791 | sync | Retrieve product attributes and availability status for a specific OLX Brazil classified listing using its page URL. |
| [`omio/search`](../models/omio/search.md) | 0.01 / call | sync | Search multi-modal transit options across trains, buses, and flights using departure and arrival place identifiers and… |
| [`open-meteo/air-quality`](../models/open-meteo/air-quality.md) | 0.0001 / call | sync | Hourly air quality forecast for any coordinates: PM2.5, PM10, ozone, NO2, CO, dust, pollen and European/US AQI. |
| [`open-meteo/archive`](../models/open-meteo/archive.md) | 0.0001 / call | sync | Historical weather by coordinates and date range from the ERA5 reanalysis, back to 1940, with hourly and daily… |
| [`open-meteo/climate`](../models/open-meteo/climate.md) | 0.0001 / call | sync | Daily climate model projections to 2050 for any coordinates, from CMIP6 high-resolution models. |
| [`open-meteo/elevation`](../models/open-meteo/elevation.md) | 0.0001 / call | sync | Terrain elevation in meters for one or more coordinates, from a 90 m digital elevation model. |
| [`open-meteo/ensemble`](../models/open-meteo/ensemble.md) | 0.0001 / call | sync | Ensemble weather forecasts by coordinates with every member of a chosen model, for forecast uncertainty and… |
| [`open-meteo/flood`](../models/open-meteo/flood.md) | 0.0001 / call | sync | Daily river discharge forecast and history for any coordinates from the GloFAS flood model. |
| [`open-meteo/forecast`](../models/open-meteo/forecast.md) | 0.0001 / call | sync | Up to 16-day hourly, daily and current weather forecast by coordinates: temperature, precipitation, wind, cloud cover… |
| [`open-meteo/geocoding`](../models/open-meteo/geocoding.md) | 0.0001 / call | sync | Look up places by name and get coordinates, country, timezone, population and elevation for use with the weather APIs. |
| [`open-meteo/historical-forecast`](../models/open-meteo/historical-forecast.md) | 0.0001 / call | sync | Archived high-resolution weather model forecasts by coordinates and date range, as they were issued. |
| [`open-meteo/marine`](../models/open-meteo/marine.md) | 0.0001 / call | sync | Hourly and daily marine forecast by coordinates: wave height, direction and period, swell and ocean currents. |
| [`open-meteo/previous-runs`](../models/open-meteo/previous-runs.md) | 0.0001 / call | sync | Weather forecasts from earlier model runs for the same coordinates, to compare how forecasts changed day by day. |
| [`open-meteo/seasonal`](../models/open-meteo/seasonal.md) | 0.0001 / call | sync | Seasonal weather forecast up to several months ahead by coordinates, from the ECMWF seasonal model. |
| [`openai/moderations`](../models/openai/moderations.md) | 0 / call | sync | Classifies text and images for potentially harmful content with OpenAI's omni-moderation model. Returns a flag,… |
| [`opensanctions/get-dataset`](../models/opensanctions/get-dataset.md) | ~0.01 | sync | With a dataset name from list_datasets, search facets or an entity's data sources. |
| [`opensanctions/get-entity`](../models/opensanctions/get-entity.md) | ~0.01 | sync | After search_entities, with an entity_id. |
| [`opensanctions/list-datasets`](../models/opensanctions/list-datasets.md) | ~0.01 | sync | To discover dataset names for search_entities (datasets / scope) and get_dataset. |
| [`opensanctions/search-entities`](../models/opensanctions/search-entities.md) | ~0.01 | sync | Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q). |
| [`openstreetmap/changesets`](../models/openstreetmap/changesets.md) | ~0.01 | sync | See who edited an area recently and with which tools; auditing a local copy. |
| [`openstreetmap/element-history`](../models/openstreetmap/element-history.md) | ~0.01 | sync | Audit how an element changed over time, or find who last edited it. |
| [`openstreetmap/geocode`](../models/openstreetmap/geocode.md) | ~0.01 | sync | Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary… |
| [`openstreetmap/get-element`](../models/openstreetmap/get-element.md) | ~0.01 | sync | Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry. |
| [`openstreetmap/map-bbox`](../models/openstreetmap/map-bbox.md) | ~0.01 | sync | A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`. |
| [`openstreetmap/notes`](../models/openstreetmap/notes.md) | ~0.01 | sync | Find open data-quality reports in an area before or after importing it. |
| [`openstreetmap/reverse-geocode`](../models/openstreetmap/reverse-geocode.md) | ~0.01 | sync | You have a lat/lon and need the OSM object and address there. |
| [`opentable/reviews`](../models/opentable/reviews.md) | 0.01 / call | sync | Get diner reviews for a restaurant on OpenTable by restaurant ID, with overall and sub-ratings, text, date and diner… |
| [`opoint/search`](../models/opoint/search.md) | 0.06 / call | async | Search global news by keyword, phrase, or boolean query with filters. |
| [`opoint/search-advanced`](../models/opoint/search-advanced.md) | 0.06 / call | async | Search news with structured expression lines and typed filter ids. |
| [`opoint/search-by-ids`](../models/opoint/search-by-ids.md) | 0.06 / call | async | Fetch specific articles by their site and article id pairs. |
| [`opoint/search-headlines`](../models/opoint/search-headlines.md) | 0.06 / call | async | Search global news and return headlines only, without article text. |
| [`opoint/suggest`](../models/opoint/suggest.md) | example: 0 | async | Translate a country, site, language, or media name into a search filter id. |
| [`oreilly-auto-parts/product`](../models/oreilly-auto-parts/product.md) | 0.01 / call | sync | Get specifications, retail pricing, localized stock availability, and promotional offers for an O'Reilly Auto Parts… |
| [`oreilly-auto-parts/search`](../models/oreilly-auto-parts/search.md) | 0.01 / call | sync | Search O'Reilly Auto Parts catalog by keywords, vehicle identifiers, or part numbers to retrieve matching items, store… |
| [`oriane/instagram-posts-search`](../models/oriane/instagram-posts-search.md) | ~0.42 | sync | Search Oriane's indexed Instagram posts, captions and engagement. |
| [`oriane/instagram-profile-lookup`](../models/oriane/instagram-profile-lookup.md) | ~0.084 | sync | Pass a canonical Instagram profile URL to look up account details in Oriane's index. |
| [`oriane/instagram-profiles-search`](../models/oriane/instagram-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed Instagram profiles, bios and follower counts. |
| [`oriane/tiktok-posts-search`](../models/oriane/tiktok-posts-search.md) | ~0.42 | sync | Search Oriane's indexed TikTok posts, captions and engagement. |
| [`oriane/tiktok-profile-lookup`](../models/oriane/tiktok-profile-lookup.md) | ~0.084 | sync | Pass a canonical TikTok profile URL to look up account details in Oriane's index. |
| [`oriane/tiktok-profiles-search`](../models/oriane/tiktok-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed TikTok profiles, bios and follower counts. |
| [`oriane/youtube-posts-search`](../models/oriane/youtube-posts-search.md) | ~0.42 | sync | Search Oriane's indexed YouTube posts, captions and engagement. |
| [`oriane/youtube-profile-lookup`](../models/oriane/youtube-profile-lookup.md) | ~0.084 | sync | Pass a canonical YouTube profile URL to look up account details in Oriane's index. |
| [`oriane/youtube-profiles-search`](../models/oriane/youtube-profiles-search.md) | ~0.42 | sync | Search Oriane's indexed YouTube profiles, bios and follower counts. |
| [`oriane/youtube-video-lookup`](../models/oriane/youtube-video-lookup.md) | ~0.084 | sync | Resolve a canonical YouTube post/video URL against Oriane's index. |
| [`overture-maps/place`](../models/overture-maps/place.md) | ~0.01 | sync | Refresh or resolve a known Overture place id; check whether a place still exists in the latest release. |
| [`overture-maps/places-in-bbox`](../models/overture-maps/places-in-bbox.md) | ~0.01 | sync | Enumerate POIs in an area: every restaurant in a neighbourhood, all gas stations in a town, business listings across a… |
| [`overture-maps/places-nearby`](../models/overture-maps/places-nearby.md) | ~0.01 | sync | Find businesses or POIs near a coordinate (coffee shops near a hotel, hospitals near an address, everything on a block). |
| [`owler/company`](../models/owler/company.md) | example: 0.001791 | sync | Retrieve firmographic data, executive leadership, financial metrics, and competitor information using an Owler company… |
| [`package-registry/crate-dependents`](../models/package-registry/crate-dependents.md) | example: 0.014395 | sync | List crates that depend on a specified Rust crate, sorted from most to least downloaded. Provide a crate name or… |
| [`package-registry/crate-downloads`](../models/package-registry/crate-downloads.md) | example: 0.001667 | sync | Retrieve daily download counts for a specified Rust crate over the past 90 days across all versions. |
| [`package-registry/crate-rankings`](../models/package-registry/crate-rankings.md) | example: 0.007188 | sync | List top-ranked Rust crates from crates.io by all-time downloads, recent downloads, newest releases, or recent… |
| [`package-registry/docker-image`](../models/package-registry/docker-image.md) | example: 0.001 | sync | Look up metadata, popularity metrics, and lifecycle timestamps for a specific public Docker Hub repository using its… |
| [`package-registry/docker-publisher`](../models/package-registry/docker-publisher.md) | example: 0.018 | sync | List public Docker Hub container repositories for a specified user or organization name, including download counts and… |
| [`package-registry/docker-search`](../models/package-registry/docker-search.md) | example: 0.018 | sync | Search public Docker Hub images matching a keyword query. Returns repository details including pull counts, star… |
| [`package-registry/docker-tags`](../models/package-registry/docker-tags.md) | example: 0.014395 | sync | List image tags, digests, and architecture metadata for a Docker Hub repository. |
| [`package-registry/gem-versions`](../models/package-registry/gem-versions.md) | example: 0.09 | sync | List release history, download counts, SHA-256 hashes, and license metadata for a specific Ruby gem by name. |
| [`package-registry/homebrew-rankings`](../models/package-registry/homebrew-rankings.md) | example: 0.06 | sync | List the top installed Homebrew formulae and their installation share over a specified time window. |
| [`package-registry/package-detail`](../models/package-registry/package-detail.md) | example: 0.001 | sync | Get metadata, dependencies, license information, and release assets for a specific software package using its registry… |
| [`package-registry/pub-dev-search`](../models/package-registry/pub-dev-search.md) | example: 0.006 | sync | Search for Dart and Flutter packages matching a keyword query. Returns package names, direct links, and registry… |
| [`package-registry/search`](../models/package-registry/search.md) | example: 0.016791 | sync | Search software packages across registries such as crates, rubygems, hex, and open_vsx using keywords and optional… |
| [`particle/advertising-co-occurrence`](../models/particle/advertising-co-occurrence.md) | ~0.05 | sync | Use for who a sponsor shares ad breaks with: the advertisers that buy the same inventory. |
| [`particle/advertising-company`](../models/particle/advertising-company.md) | ~0.01 | sync | Use for the company record behind a sponsor, an entity or a companies/search hit. |
| [`particle/advertising-company-overview`](../models/particle/advertising-company-overview.md) | ~0.05 | sync | Use for a company's podcast advertising footprint in one call, across all its brands. |
| [`particle/advertising-company-placements`](../models/particle/advertising-company-placements.md) | ~0.05 | sync | Use for the feed of a company's actual ad reads, episode by episode, to read or audit them. |
| [`particle/advertising-company-prospects`](../models/particle/advertising-company-prospects.md) | ~0.05 | sync | Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason. |
| [`particle/advertising-company-shows`](../models/particle/advertising-company-shows.md) | ~0.05 | sync | Use for where a company advertises, ranked by volume, with the reads to sample. |
| [`particle/advertising-episode`](../models/particle/advertising-episode.md) | ~0.05 | sync | Use for exactly who advertised in one episode, with the offer and where in the episode the read sits. |
| [`particle/advertising-leaderboard`](../models/particle/advertising-leaderboard.md) | ~0.05 | sync | Use for the biggest podcast advertisers overall, in a period, or on one network. |
| [`particle/advertising-leaderboard-preview`](../models/particle/advertising-leaderboard-preview.md) | ~0.05 | sync | Use for a quick read of who is spending most on podcasts this week and who is climbing. |
| [`particle/advertising-publisher`](../models/particle/advertising-publisher.md) | ~0.05 | sync | Use for how a network is monetised and who buys across it. |
| [`particle/advertising-publisher-shows`](../models/particle/advertising-publisher-shows.md) | ~0.05 | sync | Use for which of a network's shows carry the advertising. |
| [`particle/advertising-publisher-sponsors`](../models/particle/advertising-publisher-sponsors.md) | ~0.05 | sync | Use for who buys a network, and which of them buy it as a bundle: sort by podcast_coverage with a minimum. |
| [`particle/advertising-publishers-leaderboard`](../models/particle/advertising-publishers-leaderboard.md) | ~0.05 | sync | Use for which networks carry the most advertising, or monetise their catalogue most densely. |
| [`particle/advertising-show`](../models/particle/advertising-show.md) | ~0.05 | sync | Use for who sponsors a show and how heavily it is monetised. |
| [`particle/advertising-show-prospects`](../models/particle/advertising-show-prospects.md) | ~0.05 | sync | Use as a prospecting list for a show selling its own inventory: who buys shows like mine and has not bought me. |
| [`particle/advertising-show-sponsors`](../models/particle/advertising-show-sponsors.md) | ~0.05 | sync | Use for every advertiser on one show with counts and recency, or one company's brands on it. |
| [`particle/advertising-sponsor`](../models/particle/advertising-sponsor.md) | ~0.05 | sync | Use to find who is buying advertising, or to go from a sponsor back to the company paying for it. |
| [`particle/advertising-sponsor-publishers`](../models/particle/advertising-sponsor-publishers.md) | ~0.05 | sync | Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying… |
| [`particle/advertising-sponsor-segments`](../models/particle/advertising-sponsor-segments.md) | ~0.05 | sync | Use to read the actual ad reads for a sponsor, then podcasts/segment/transcript for the words of one. |
| [`particle/advertising-sponsor-shows`](../models/particle/advertising-sponsor-shows.md) | ~0.05 | sync | Use for where an advertiser buys: the canonical footprint of one sponsor, or of a whole company across its brands. |
| [`particle/advertising-sponsors`](../models/particle/advertising-sponsors.md) | ~0.05 | sync | Use to find a sponsor by name or by company and pick up its id. |
| [`particle/advertising-sponsors-trending`](../models/particle/advertising-sponsors-trending.md) | ~0.05 | sync | Use for which advertisers are ramping podcast spend right now, by airdate. |
| [`particle/advertising-timeseries`](../models/particle/advertising-timeseries.md) | ~0.05 | sync | Use for how an advertiser's podcast spend trends by week or month, optionally on one show or network, and its… |
| [`particle/bias-publisher`](../models/particle/bias-publisher.md) | ~0.05 | sync | Use for a network's political profile as a whole: how political its catalogue is and which way it leans. |
| [`particle/bias-publisher-shows`](../models/particle/bias-publisher-shows.md) | ~0.05 | sync | Use to list a network's shows by political lean, or only the ones in a bucket. |
| [`particle/bias-publishers-by-bucket`](../models/particle/bias-publishers-by-bucket.md) | ~0.05 | sync | Use for which publishers carry the most shows of one lean: the flip of a publisher's own bias profile. |
| [`particle/bias-publishers-leaderboard`](../models/particle/bias-publishers-leaderboard.md) | ~0.05 | sync | Use for which networks lean furthest left or right, are most political, or most ideologically diverse. |
| [`particle/bias-show`](../models/particle/bias-show.md) | ~0.05 | sync | Use for where a show sits politically and why, with the evidence to quote. |
| [`particle/charts-chart`](../models/particle/charts-chart.md) | ~0.1 | sync | Use for what podcasts are talking about most this week in one domain: the most-mentioned shows, films, games, teams or… |
| [`particle/charts-list`](../models/particle/charts-list.md) | ~0.1 | sync | Use to see which charts exist (all, tv-series, movies, video-games, nfl, nba, guests and so on) and who leads each,… |
| [`particle/companies-competitors`](../models/particle/companies-competitors.md) | ~0.05 | sync | Use for a company's competitive set with the reason each one is on it, before comparing their podcast presence or… |
| [`particle/companies-external-links`](../models/particle/companies-external-links.md) | ~0.03 | sync | Use to get a company's handles, domain, CIK or ticker. |
| [`particle/companies-people`](../models/particle/companies-people.md) | ~0.05 | sync | Use to find executives and role holders at a company, or the marketing, brand and partnerships contacts a sponsorship… |
| [`particle/companies-products`](../models/particle/companies-products.md) | ~0.05 | sync | Use to see what a company sells, structured by segment and product line, for example to match an ad read's offer to a… |
| [`particle/companies-search`](../models/particle/companies-search.md) | ~0.01 | sync | Use to resolve a company by name, ticker, domain, CIK or Wikidata QID to the slug every company capability takes. |
| [`particle/entities-list`](../models/particle/entities-list.md) | ~0.01 | sync | Use for the most-discussed entities overall, in one show, or of one kind, or to fetch several entities by slug at once. |
| [`particle/entities-lookup`](../models/particle/entities-lookup.md) | ~0.01 | sync | Use when you hold a LinkedIn slug, a handle, a domain, a ticker or a CIK and need the Particle person or company: the… |
| [`particle/entities-mentions`](../models/particle/entities-mentions.md) | ~0.01 | sync | Use to resolve an entity slug to its record and its linked company or person. |
| [`particle/entities-search`](../models/particle/entities-search.md) | ~0.01 | sync | Use to turn what someone typed into a specific person, company or entity and its slug, before asking what was said… |
| [`particle/entities-topic`](../models/particle/entities-topic.md) | ~0.01 | sync | Use to place a topic in the taxonomy and see its neighbours. |
| [`particle/entities-topics`](../models/particle/entities-topics.md) | ~0.03 | sync | Use to find the topic_id that podcasts/search, podcasts/list and the guest capabilities filter on. |
| [`particle/entities-types`](../models/particle/entities-types.md) | ~0.03 | sync | Use to see what the type filter on entities/list can take. |

Page 18 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-17.md) · [Next page](api-19.md)
