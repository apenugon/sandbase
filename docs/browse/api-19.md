# SandBase data APIs · `particle/people-external-links` to `pipixia/app/search`

Page 19 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-18.md) · [Next page](api-20.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`particle/people-external-links`](../models/particle/people-external-links.md) | ~0.03 | sync | Use to get a person's LinkedIn or social handles. |
| [`particle/people-guest`](../models/particle/people-guest.md) | ~0.03 | sync | Use when the question is about someone as a podcast guest: how often they appear, where, and since when. |
| [`particle/people-guest-appearances`](../models/particle/people-guest-appearances.md) | ~0.03 | sync | Use for where someone has appeared, episode by episode, to read what they said: take episode.id to podcasts/transcript… |
| [`particle/people-guest-pitch-list`](../models/particle/people-guest-pitch-list.md) | ~0.05 | sync | Use to build a pitch list for a guest: the shows most like the ones that already booked them, with the venues to cite. |
| [`particle/people-guest-shows`](../models/particle/people-guest-shows.md) | ~0.03 | sync | Use for the set of shows behind a guest rather than the episodes: which shows book them and how often. |
| [`particle/people-guests`](../models/particle/people-guests.md) | ~0.03 | sync | Use to find guests by name, by show, by topic or by how often they appear, and pick up the person slug. |
| [`particle/people-guests-trending`](../models/particle/people-guests-trending.md) | ~0.05 | sync | Use for who is doing the podcast circuit right now: a book launch, a product unveil, a news moment, or someone new. |
| [`particle/people-profile`](../models/particle/people-profile.md) | ~0.01 | sync | Use to go from a name on an episode to the person: who they are, where they work and worked, and their profile links. |
| [`particle/people-show-guests`](../models/particle/people-show-guests.md) | ~0.03 | sync | Use for who has been on a show and how often. |
| [`particle/people-show-recommended-guests`](../models/particle/people-show-recommended-guests.md) | ~0.05 | sync | Use as a booking pipeline for a show: guests its peers chose that it has not had yet. |
| [`particle/podcasts-clips`](../models/particle/podcasts-clips.md) | ~0.03 | sync | Use to browse quotable moments by show, speaker or kind. |
| [`particle/podcasts-episode`](../models/particle/podcasts-episode.md) | ~0.01 | sync | Use episode.id from a search match to get the full record and, when available, its web URL or direct audio stream. |
| [`particle/podcasts-episode-clips`](../models/particle/podcasts-episode-clips.md) | ~0.01 | sync | Use for the quotable moments of an episode as bounded, playable ranges with a kind and a speaker. |
| [`particle/podcasts-episode-entities`](../models/particle/podcasts-episode-entities.md) | ~0.03 | sync | Use for what an episode was about in named things: the companies, people and products it discussed, ranked by salience. |
| [`particle/podcasts-episode-related`](../models/particle/podcasts-episode-related.md) | ~0.03 | sync | Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode. |
| [`particle/podcasts-episode-segments`](../models/particle/podcasts-episode-segments.md) | ~0.03 | sync | Use to see the structure of an episode and pick the section to read: which time ranges are ads to skip, where the… |
| [`particle/podcasts-episode-speakers`](../models/particle/podcasts-episode-speakers.md) | ~0.03 | sync | Use to find who was on an episode and in what role, with the person slug to follow into people/profile or people/guest. |
| [`particle/podcasts-episode-topics`](../models/particle/podcasts-episode-topics.md) | ~0.03 | sync | Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes. |
| [`particle/podcasts-episodes-feed`](../models/particle/podcasts-episodes-feed.md) | ~0.01 | sync | Use to poll for new episodes of a set of shows or topics as they are transcribed: a resumable, strictly ordered pull. |
| [`particle/podcasts-episodes-list`](../models/particle/podcasts-episodes-list.md) | ~0.01 | sync | Use for episode-level filtering without dialogue: every episode a person spoke on, every episode featuring a company,… |
| [`particle/podcasts-episodes-lookup`](../models/particle/podcasts-episodes-lookup.md) | ~0.01 | sync | Use when you hold a Spotify or Apple Podcasts episode link, a platform episode id, or an RSS guid and need the… |
| [`particle/podcasts-episodes-search`](../models/particle/podcasts-episodes-search.md) | ~0.03 | sync | Use to find podcast episodes and conversations that discussed a topic, such as podcast conversations about AI agents,… |
| [`particle/podcasts-episodes-timeseries`](../models/particle/podcasts-episodes-timeseries.md) | ~0.01 | sync | Use for a trend rather than a list: how often a person appeared by month, how a show's output changed, how many… |
| [`particle/podcasts-list`](../models/particle/podcasts-list.md) | ~0.01 | sync | Use to browse shows by attribute rather than by name: a topic, a language, a brand-suitability tier, a length band, a… |
| [`particle/podcasts-lookup`](../models/particle/podcasts-lookup.md) | ~0.01 | sync | Use when you already hold an Apple collection id, Spotify show id, YouTube channel id or RSS feed URL and need the… |
| [`particle/podcasts-mentions`](../models/particle/podcasts-mentions.md) | ~0.03 | sync | Use for every line of dialogue about one person or company across podcasts: the read-everything-about-X call. |
| [`particle/podcasts-mentions-timeseries`](../models/particle/podcasts-mentions-timeseries.md) | ~0.03 | sync | Use for how mentions of a person or company trend by day, week or month, optionally within one show or network. |
| [`particle/podcasts-publisher`](../models/particle/podcasts-publisher.md) | ~0.03 | sync | Use to go from a show's publisher reference to the network record. |
| [`particle/podcasts-publisher-shows`](../models/particle/podcasts-publisher-shows.md) | ~0.03 | sync | Use to walk a network's catalogue by audience. |
| [`particle/podcasts-publishers`](../models/particle/podcasts-publishers.md) | ~0.03 | sync | Use to find a network's slug by name before asking about its shows, advertising, bias or suitability. |
| [`particle/podcasts-search`](../models/particle/podcasts-search.md) | ~0.01 | sync | Use to turn a show name into its slug and record. |
| [`particle/podcasts-segments`](../models/particle/podcasts-segments.md) | ~0.01 | sync | Use to pull one kind of section across a show: every interview, every ad read, every topic discussion in a date range. |
| [`particle/podcasts-show`](../models/particle/podcasts-show.md) | ~0.01 | sync | Use when a search or an episode record gave you a podcast id and the full show record is needed, including the… |
| [`particle/podcasts-show-episodes`](../models/particle/podcasts-show-episodes.md) | ~0.03 | sync | Use to get from a show to its episodes and their ids: the latest episode, an episode by title, or the run of episodes… |
| [`particle/podcasts-show-external-links`](../models/particle/podcasts-show-external-links.md) | ~0.03 | sync | Use to get a show's Apple, Spotify or YouTube ids and links, its social handles, or its website. |
| [`particle/podcasts-show-format`](../models/particle/podcasts-show-format.md) | ~0.03 | sync | Use for the exact rates and distributions behind a show's format: how often it has guests, how long episodes run, how… |
| [`particle/podcasts-show-mentions`](../models/particle/podcasts-show-mentions.md) | ~0.03 | sync | Use for how much one show talks about a person or company: an episode-level roll-up inside one podcast. |
| [`particle/podcasts-show-ratings`](../models/particle/podcasts-show-ratings.md) | ~0.01 | sync | Use to read what listeners wrote about a show. |
| [`particle/podcasts-show-ratings-summary`](../models/particle/podcasts-show-ratings-summary.md) | ~0.03 | sync | Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in… |
| [`particle/podcasts-show-related`](../models/particle/podcasts-show-related.md) | ~0.03 | sync | Use for shows like this one: competitive sets, a listener's next show, or the peer set a sponsor or guest pitch cites. |
| [`particle/podcasts-topics`](../models/particle/podcasts-topics.md) | ~0.03 | sync | Use to see which subject areas have the most shows. |
| [`particle/podcasts-transcript`](../models/particle/podcasts-transcript.md) | ~0.03 | sync | Use to read a whole episode rather than the excerpt a search returned. |
| [`particle/podcasts-transcript-mentions`](../models/particle/podcasts-transcript-mentions.md) | ~0.03 | sync | Use to see exactly where and how a company, person or product was discussed within one episode, with the dialogue… |
| [`particle/podcasts-transcript-preview`](../models/particle/podcasts-transcript-preview.md) | ~0.03 | sync | Use to read what was being said at a timestamp, or the opening of an episode, at a fifth of the full transcript's price. |
| [`particle/rankings-categories`](../models/particle/rankings-categories.md) | ~0.03 | sync | Use to find the category_slug the chart capabilities take. |
| [`particle/rankings-charts`](../models/particle/rankings-charts.md) | ~0.05 | sync | Use for today's chart: the US Apple overall top podcasts with no arguments, or a country and category. |
| [`particle/rankings-countries`](../models/particle/rankings-countries.md) | ~0.03 | sync | Use to find the country codes the chart capabilities take. |
| [`particle/rankings-history`](../models/particle/rankings-history.md) | ~0.05 | sync | Use for how a chart looked on past days, or how one show moved within it. |
| [`particle/rankings-movers`](../models/particle/rankings-movers.md) | ~0.05 | sync | Use for what debuted, climbed, fell or dropped off a chart since yesterday or over a window. |
| [`particle/rankings-show`](../models/particle/rankings-show.md) | ~0.05 | sync | Use for where a show charts today, everywhere it charts. |
| [`particle/rankings-show-history`](../models/particle/rankings-show-history.md) | ~0.05 | sync | Use for a show's chart trajectory over time. |
| [`particle/rankings-show-summary`](../models/particle/rankings-show-summary.md) | ~0.05 | sync | Use for how big a show is on the charts in one call: its best rank and how widely it charts. |
| [`particle/rankings-sources`](../models/particle/rankings-sources.md) | ~0.03 | sync | Use to check which chart sources exist and how fresh the snapshot is. |
| [`particle/suitability-category-publishers`](../models/particle/suitability-category-publishers.md) | ~0.05 | sync | Use to pivot on one category for a regulated or family brand: which networks carry the most, or least, alcohol,… |
| [`particle/suitability-guest`](../models/particle/suitability-guest.md) | ~0.05 | sync | Use for what kind of shows a guest tends to appear on, in brand-safety terms. |
| [`particle/suitability-publisher`](../models/particle/suitability-publisher.md) | ~0.05 | sync | Use for how brand-safe a network's catalogue is as a whole and where its exposure sits. |
| [`particle/suitability-publisher-shows`](../models/particle/suitability-publisher-shows.md) | ~0.05 | sync | Use to build an inclusion or exclusion list inside one network: its shows by tier, or the ones exposed in a category. |
| [`particle/suitability-publishers-leaderboard`](../models/particle/suitability-publishers-leaderboard.md) | ~0.05 | sync | Use for the safest or riskiest networks to buy, or the most broadly placeable. |
| [`particle/suitability-show`](../models/particle/suitability-show.md) | ~0.05 | sync | Use for whether a show is safe to advertise on and in which categories it is exposed, with the evidence. |
| [`patreon/explore`](../models/patreon/explore.md) | examples: 0.002084–0.006252 | sync | List ranked creators within a specific Patreon directory category. Requires a category identifier such as podcasts or… |
| [`patreon/profile`](../models/patreon/profile.md) | example: 0.002084 | sync | Look up public Patreon creator profile details using a creator handle, username slug, or profile URL. |
| [`patreon/search`](../models/patreon/search.md) | examples: 0.036–0.108 | sync | Search for Patreon profiles by keyword to retrieve public account metadata, patron totals, and post counts. |
| [`patreon/user-posts`](../models/patreon/user-posts.md) | examples: 0.002084–0.006252 | sync | List public posts and engagement statistics for a Patreon creator using their profile handle or vanity URL. |
| [`perplexity/search`](../models/perplexity/search.md) | ~0.002 | sync | Ask Perplexity a web-grounded question and receive an answer with source citations. |
| [`pexels/search-photos`](../models/pexels/search-photos.md) | ~0.0066 | sync | Search Pexels for free stock photos by keyword. Returns image URLs in several sizes, dimensions, alt text, the… |
| [`pinduoduo/categories`](../models/pinduoduo/categories.md) | example: 0.0045 | sync | List Pinduoduo product categories arranged in a flattened three-level hierarchy. Filter by a top-level category… |
| [`pinduoduo/category-products`](../models/pinduoduo/category-products.md) | example: 0.008334 | sync | List Pinduoduo products within a designated category, returning pricing tiers, sales metrics, and merchant details. |
| [`pinduoduo/channel-feed`](../models/pinduoduo/channel-feed.md) | example: 0.045 | sync | List product listings from a specific Pinduoduo channel section using its channel identifier. Returns paginated… |
| [`pinduoduo/channels`](../models/pinduoduo/channels.md) | example: 0.0045 | sync | List navigation sections and subsection hierarchies across Pinduoduo channels with an optional result limit. |
| [`pinduoduo/flash-sales`](../models/pinduoduo/flash-sales.md) | example: 0.045 | sync | List active limited-time flash sale products from Pinduoduo with an optional result count limit. |
| [`pinduoduo/home-feed`](../models/pinduoduo/home-feed.md) | example: 0.015 | sync | List products featured on the standard Pinduoduo mobile home page using page tokens for pagination. |
| [`pinduoduo/live-ranking`](../models/pinduoduo/live-ranking.md) | example: 0.045 | sync | List currently active broadcast rooms on the Pinduoduo live channel with viewer metrics and shop identifiers. |
| [`pinduoduo/product-detail`](../models/pinduoduo/product-detail.md) | example: 0.008334 | sync | Retrieve detailed product information, pricing tiers, stock levels, and SKU specifications from Pinduoduo using a… |
| [`pinduoduo/reviews`](../models/pinduoduo/reviews.md) | example: 0.025001 | sync | List buyer reviews for a specific Pinduoduo product by product ID or product URL, with options to filter by review… |
| [`pinduoduo/search`](../models/pinduoduo/search.md) | example: 0.008334 | sync | Search for products on Pinduoduo by keyword and retrieve product listings with pricing, sales estimates, and shop… |
| [`pinduoduo/search-suggest`](../models/pinduoduo/search-suggest.md) | example: 0.0045 | sync | Get search autocomplete suggestions and trending query tags from Pinduoduo for a given text prefix. |
| [`pinduoduo/selection-categories`](../models/pinduoduo/selection-categories.md) | example: 0.0045 | sync | List Pinduoduo selection categories and promotional classifications across multiple tiers, with an optional record… |
| [`pinduoduo/shop-info`](../models/pinduoduo/shop-info.md) | example: 0.009 | sync | Retrieve profile information, follower counts, sales volume labels, and category catalogs for a Pinduoduo shop using… |
| [`pinduoduo/shop-products`](../models/pinduoduo/shop-products.md) | example: 0.008334 | sync | Lists products on sale from a specific Pinduoduo shop using its shop ID or store URL. |
| [`pinduoduo/subsidy-check`](../models/pinduoduo/subsidy-check.md) | example: 0.009 | sync | Look up whether specific Pinduoduo products participate in the Ten Billion Subsidy programme using product IDs or… |
| [`pinduoduo/subsidy-products`](../models/pinduoduo/subsidy-products.md) | example: 0.045 | sync | List products featured in the Pinduoduo Ten Billion Subsidy section with optional item truncation. Accepts an optional… |
| [`pinduoduo/trending-searches`](../models/pinduoduo/trending-searches.md) | example: 0.0045 | sync | List the trending search keywords displayed under the Pinduoduo search box along with their ranking and search box… |
| [`pinterest/ad-detail`](../models/pinterest/ad-detail.md) | example: 0.001 | sync | Retrieve targeting criteria, estimated reach, and creative metadata for a specific Pinterest advertisement using its… |
| [`pinterest/ads`](../models/pinterest/ads.md) | example: 0.002396 | sync | List advertisements running on Pinterest filtered by country, date range, and demographic targeting criteria. |
| [`pinterest/advertiser-search`](../models/pinterest/advertiser-search.md) | example: 0.002396 | sync | Search for Pinterest advertisers by name prefix and retrieve matching account names with their search ranks. |
| [`pinterest/board`](../models/pinterest/board.md) | 0.018 / call | sync | Returns a paginated list of pins from a specified Pinterest board URL, including pin metadata, images, and aggregated… |
| [`pinterest/board-collaborators`](../models/pinterest/board-collaborators.md) | example: 0.045 | sync | List the collaborators of a Pinterest group board using its URL or path. Returns user profile details, follower… |
| [`pinterest/board-detail`](../models/pinterest/board-detail.md) | example: 0.002084 | sync | Get metadata and statistics for a Pinterest board using its URL. |
| [`pinterest/board-recent-pins`](../models/pinterest/board-recent-pins.md) | example: 0.002084 | sync | List recent pins from a Pinterest board using a board URL or path. |
| [`pinterest/board-recommendations`](../models/pinterest/board-recommendations.md) | example: 0.026396 | sync | List recommended pins suggested for a specific Pinterest board using its URL. Returns image URLs, engagement metrics,… |
| [`pinterest/board-search`](../models/pinterest/board-search.md) | example: 0.036 | sync | Search Pinterest boards by keyword and retrieve board metadata, pin counts, and owner details. |
| [`pinterest/board-sections`](../models/pinterest/board-sections.md) | example: 0.06 | sync | List the sections organized within a specific Pinterest board using its URL or path. |
| [`pinterest/comment-likers`](../models/pinterest/comment-likers.md) | example: 0.025001 | sync | List users who liked a specific Pinterest comment using its comment identifier. Returns profile details such as… |
| [`pinterest/comment-replies`](../models/pinterest/comment-replies.md) | example: 0.048 | sync | List replies to a specific Pinterest comment using its comment ID. Returns reply message text, author profile… |
| [`pinterest/comments`](../models/pinterest/comments.md) | example: 0.024 | sync | List user comments, feedback, and reaction metrics for a specified Pinterest pin using its thread ID or pin URL. |
| [`pinterest/domain-info`](../models/pinterest/domain-info.md) | example: 0.009 | sync | Look up Pinterest platform metadata, internal identifiers, and associated pin thumbnails for a target website domain. |
| [`pinterest/featured-boards`](../models/pinterest/featured-boards.md) | example: 0.045 | sync | List currently featured boards on Pinterest along with engagement counts, descriptions, and owner details. |
| [`pinterest/followers-list`](../models/pinterest/followers-list.md) | example: 0.071749 | sync | List followers of a specific Pinterest account using their username. Returns profile details, follower counts, and… |
| [`pinterest/following-list`](../models/pinterest/following-list.md) | example: 0.045 | sync | List the accounts that a target Pinterest user follows using their profile handle. |
| [`pinterest/image-search`](../models/pinterest/image-search.md) | example: 0.045 | sync | Search Pinterest pins that visually match an input image or cropped region. Returns pin details including image links,… |
| [`pinterest/interest-search`](../models/pinterest/interest-search.md) | example: 0.045 | sync | Search Pinterest's official interest categories by keyword to retrieve matching taxonomy topics and their IDs. |
| [`pinterest/keyword-audience`](../models/pinterest/keyword-audience.md) | example: 0.024 | sync | Get the age and gender breakdown of users who searched for a specific keyword on Pinterest over the past year. |
| [`pinterest/keyword-trend`](../models/pinterest/keyword-trend.md) | example: 0.001188 | sync | Get historical weekly search trend metrics and predictions for specific Pinterest keywords across target regions. |
| [`pinterest/merchant-info`](../models/pinterest/merchant-info.md) | example: 0.009 | sync | Look up verified merchant details, compliance records, and profile badges for a Pinterest account using its username. |
| [`pinterest/pin`](../models/pinterest/pin.md) | 0.018 / call | sync | Returns detailed information for a single Pinterest pin using its page URL. Supports an optional setting to return a… |
| [`pinterest/pin-keywords`](../models/pinterest/pin-keywords.md) | example: 0.045 | sync | Get keyword tags and search guide phrases linked to a specific Pinterest pin using its URL or numeric ID. |
| [`pinterest/pin-stats`](../models/pinterest/pin-stats.md) | example: 0.001 | sync | Look up engagement metrics for a specific Pinterest pin using its thread identifier. Returns save, comment, and tried… |
| [`pinterest/product-categories`](../models/pinterest/product-categories.md) | example: 0.001 | sync | List the taxonomy of Pinterest product categories including category identifiers, hierarchical relationships, and… |
| [`pinterest/product-category-trends`](../models/pinterest/product-category-trends.md) | example: 0.0045 | sync | Get historical weekly trend metrics for a specific Pinterest product category using its numeric category identifier. |
| [`pinterest/product-search`](../models/pinterest/product-search.md) | example: 0.032396 | sync | Search Pinterest for shoppable product pins matching specific keywords, price boundaries, and retailer domains. |
| [`pinterest/profile`](../models/pinterest/profile.md) | example: 0.002084 | sync | Get public profile metrics, account metadata, and content totals for a Pinterest user by their handle. |
| [`pinterest/related-keyword-trends`](../models/pinterest/related-keyword-trends.md) | example: 0.001 | sync | Look up search terms related to a specified keyword along with their weekly relative search volume over time. Filter… |
| [`pinterest/related-pins`](../models/pinterest/related-pins.md) | example: 0.002876 | sync | Get Pins related to a target Pin using its URL or numeric ID. |
| [`pinterest/resolve-pin`](../models/pinterest/resolve-pin.md) | example: 0.001 | sync | Look up standard numeric Pin IDs and direct Pin links using an encrypted identifier, author username, and image URL. |
| [`pinterest/search`](../models/pinterest/search.md) | 0.018 / call | sync | Search Pinterest pins by keyword and get pin IDs, URLs, titles, descriptions and images, with cursor pagination. |
| [`pinterest/search-refinements`](../models/pinterest/search-refinements.md) | example: 0.002396 | sync | Get suggested search guide filters, attribute categories, and related search phrases for a specified keyword on… |
| [`pinterest/search-suggest`](../models/pinterest/search-suggest.md) | example: 0.003583 | sync | Get autocomplete search queries and account suggestions for a specified keyword on Pinterest. |
| [`pinterest/seasonal-moment-trends`](../models/pinterest/seasonal-moment-trends.md) | example: 0.025001 | sync | Look up seasonal engagement timelines and trend metrics for specific holidays or events on Pinterest by moment name… |
| [`pinterest/seasonal-moments`](../models/pinterest/seasonal-moments.md) | example: 0.001 | sync | List ranked seasonal events and holiday trends on Pinterest with timing milestones like takeoff dates, peak dates, and… |
| [`pinterest/section-pins`](../models/pinterest/section-pins.md) | example: 0.024 | sync | List pins located within a specific Pinterest board section using its section ID. |
| [`pinterest/shop-search`](../models/pinterest/shop-search.md) | example: 0.045 | sync | Search shoppable product Pins from Pinterest's Window Shop by keyword. Returns product listings with merchant links,… |
| [`pinterest/similar-pins`](../models/pinterest/similar-pins.md) | example: 0.048 | sync | Get visually and contextually similar Pinterest pins based on an existing pin URL or identifier. |
| [`pinterest/today-articles`](../models/pinterest/today-articles.md) | example: 0.045 | sync | List curated editorial articles and trending stories featured on the Pinterest Today tab without requiring any input… |
| [`pinterest/topic-categories`](../models/pinterest/topic-categories.md) | example: 0.001 | sync | List featured topic categories on Pinterest along with category identifiers, ranks, and cover images without requiring… |
| [`pinterest/topic-info`](../models/pinterest/topic-info.md) | example: 0.001188 | sync | Look up topic information from Pinterest, including follower counts, related boards, subtopics, and trending searches… |
| [`pinterest/topic-pins`](../models/pinterest/topic-pins.md) | example: 0.036 | sync | List pins associated with a specific Pinterest topic using a topic ID or topic URL. |
| [`pinterest/trend-reports`](../models/pinterest/trend-reports.md) | example: 0.001 | sync | Retrieve curated Pinterest trend reports containing trending topics, descriptions, related search terms, and sample… |
| [`pinterest/trending-keywords`](../models/pinterest/trending-keywords.md) | example: 0.06 | sync | List trending search terms and keyword growth metrics on Pinterest by geographic region and trend timeframe. |
| [`pinterest/trending-product-categories`](../models/pinterest/trending-product-categories.md) | example: 0.001 | sync | List trending product categories on Pinterest with growth metrics filtered by geographic region, age, and gender. |
| [`pinterest/trending-topics`](../models/pinterest/trending-topics.md) | example: 0.001 | sync | List current trending topics on Pinterest by geographic region, including monthly growth metrics, related keywords,… |
| [`pinterest/user-boards`](../models/pinterest/user-boards.md) | 0.018 / call | sync | Get a Pinterest user's boards by username: board name, URL, description, pin and follower counts, cover images and… |
| [`pinterest/user-created-pins`](../models/pinterest/user-created-pins.md) | example: 0.003583 | sync | List original Pins attributed to a specific Pinterest profile using an account username. Returns media links,… |
| [`pinterest/user-following-boards`](../models/pinterest/user-following-boards.md) | example: 0.045 | sync | List the Pinterest boards that a specific user follows using their username. Returns board metadata, follower counts,… |
| [`pinterest/user-pin-search`](../models/pinterest/user-pin-search.md) | example: 0.045 | sync | Search for pins saved by a specific Pinterest user matching a keyword query. |
| [`pinterest/user-posts`](../models/pinterest/user-posts.md) | examples: 0.002084–0.006252 | sync | Retrieve pins posted by a specified Pinterest profile using their username handle. Returns media links, engagement… |
| [`pinterest/user-saved-pins`](../models/pinterest/user-saved-pins.md) | example: 0.001 | sync | Retrieve pins saved by a specific Pinterest user profile. Provide a username to fetch pin details, board associations,… |
| [`pinterest/user-search`](../models/pinterest/user-search.md) | example: 0.036 | sync | Search Pinterest profiles by keyword to retrieve account metrics, verification badges, and profile details. |
| [`pinterest/user-story-pins`](../models/pinterest/user-story-pins.md) | example: 0.045 | sync | Lists Idea Pins published by a specific Pinterest user handle with engagement counts, media URLs, and linked boards. |
| [`pipixia/app/hashtag-detail`](../models/pipixia/app/hashtag-detail.md) | 0.001 / call | sync | Retrieves metadata and profile assets for a specific Pipixia hashtag by its unique identifier. |
| [`pipixia/app/hashtag-post-list`](../models/pipixia/app/hashtag-post-list.md) | 0.001 / call | sync | Returns a list of posts associated with a specific hashtag on Pipixia. Filter by hashtag identifier, sort options, and… |
| [`pipixia/app/home-feed`](../models/pipixia/app/home-feed.md) | 0.001 / call (free quota) | sync | Returns recommended posts from the Pipixia home feed. Supports cursor-based pagination to browse subsequent pages of… |
| [`pipixia/app/home-short-drama-feed`](../models/pipixia/app/home-short-drama-feed.md) | 0.001 / call | sync | Returns short drama and novel recommendations from the Pipixia home feed. Supports pagination to browse through items… |
| [`pipixia/app/hot-search-board-detail`](../models/pipixia/app/hot-search-board-detail.md) | 0.001 / call | sync | Returns detailed items from a Pipixia hot search board, including item identifiers, like metrics, and highlighted… |
| [`pipixia/app/hot-search-board-list`](../models/pipixia/app/hot-search-board-list.md) | 0.001 / call (free quota) | sync | Get the Pipixia hot search boards: trending posts with daily likes and top comments. |
| [`pipixia/app/hot-search-words`](../models/pipixia/app/hot-search-words.md) | 0.001 / call | sync | Returns the current list of trending search keywords from Pipixia. Helps track popular search topics and user query… |
| [`pipixia/app/increase-post-view-count`](../models/pipixia/app/increase-post-view-count.md) | 0.001 / call | sync | Registers an increment for a Pipixia post view count using the specified cell ID. Returns a status code along with a… |
| [`pipixia/app/post-comment-list`](../models/pipixia/app/post-comment-list.md) | 0.001 / call | sync | Returns comments for a Pipixia post using its video identifier. Supports cursor-based pagination and cell type… |
| [`pipixia/app/post-detail`](../models/pipixia/app/post-detail.md) | 0.001 / call (free quota) | sync | Returns detailed data for a Pipixia post, including video and photo content, using a specific post identifier and… |
| [`pipixia/app/post-statistics`](../models/pipixia/app/post-statistics.md) | 0.001 / call | sync | Returns engagement metrics and statistics for a single Pipixia post using its identifier. Includes figures such as… |
| [`pipixia/app/search`](../models/pipixia/app/search.md) | 0.001 / call (free quota) | sync | Search Pipixia (ByteDance humor community) by keyword across posts, videos, images, users and hashtags. |

Page 19 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-18.md) · [Next page](api-20.md)
