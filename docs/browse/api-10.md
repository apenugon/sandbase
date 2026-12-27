# SandBase data APIs · `flickr/search` to `google-shopping/immersive-product`

Page 10 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-9.md) · [Next page](api-11.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`flickr/search`](../models/flickr/search.md) | 0.036–0.18 | sync | Search Flickr photos and videos matching a query keyword. Returns media URLs, titles, author details, and timestamp… |
| [`flickr/tag`](../models/flickr/tag.md) | 0.014395 | sync | Retrieve the latest public photos matching one or more tags on Flickr. Accepts up to ten comma-separated tags and an… |
| [`flickr/user-favorites`](../models/flickr/user-favorites.md) | 0.014395 | sync | List up to 20 of the most recently favorited photos for a specified Flickr user account. |
| [`flickr/user-posts`](../models/flickr/user-posts.md) | 0.036–0.18 | sync | List uploaded photos and videos for a target Flickr account using its internal NSID. |
| [`flightradar24/flights`](../models/flightradar24/flights.md) | 0.01 / call | sync | Get live flights from Flightradar24 by airport, flight number, airline, aircraft type or map bounds, with position,… |
| [`flipp/get-flyer`](../models/flipp/get-flyer.md) | ~0.01 | sync | Reading a retailer's weekly ad item by item. |
| [`flipp/list-flyers`](../models/flipp/list-flyers.md) | ~0.01 | sync | Finding which retailers post a weekly ad near a location, or a flyer id for get_flyer. |
| [`flipp/search-deals`](../models/flipp/search-deals.md) | ~0.01 | sync | Comparing who has an item on sale this week near a location, or finding coupons for a brand. |
| [`foreplay/ad-search`](../models/foreplay/ad-search.md) | ~0.0525 | sync | Search the Foreplay library of live and past social ads from Facebook, Instagram, TikTok, YouTube and more by keyword,… |
| [`foreplay/brand-ads`](../models/foreplay/brand-ads.md) | ~0.0525 | sync | List the social ads a brand has run by Foreplay brand ID, with creative, copy, platforms, run dates and landing page,… |
| [`foreplay/brand-analytics`](../models/foreplay/brand-analytics.md) | ~0.1225 | sync | Get ad analytics for a brand by Foreplay brand ID: active and total ads, formats, platforms, launch cadence and… |
| [`foreplay/brands-by-domain`](../models/foreplay/brands-by-domain.md) | ~0.0175 | sync | Find the advertiser brands Foreplay tracks for a website domain, with brand ID, name, logo and ad counts, to use in… |
| [`forexfactory/event-detail`](../models/forexfactory/event-detail.md) | ~0.01 | sync | After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series). |
| [`forexfactory/event-graph`](../models/forexfactory/event-graph.md) | ~0.01 | sync | For charting or computing over an indicator's history; event_history gives the same releases as paged strings with… |
| [`forexfactory/event-history`](../models/forexfactory/event-history.md) | ~0.01 | sync | To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the… |
| [`forexfactory/list-events`](../models/forexfactory/list-events.md) | ~0.01 | sync | To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail,… |
| [`forexfactory/search-events`](../models/forexfactory/search-events.md) | ~0.01 | sync | To find an indicator series (e.g. |
| [`fred/category`](../models/fred/category.md) | 1e-05 / call | sync | category from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-children`](../models/fred/category-children.md) | 1e-05 / call | sync | Get Category Children from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-related`](../models/fred/category-related.md) | 1e-05 / call | sync | Get Category Related from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-related-tags`](../models/fred/category-related-tags.md) | 1e-05 / call | sync | Get Category Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-series`](../models/fred/category-series.md) | 1e-05 / call | sync | Get Category Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/category-tags`](../models/fred/category-tags.md) | 1e-05 / call | sync | Get Category Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-regional-data`](../models/fred/geo-regional-data.md) | 1e-05 / call | sync | GeoFRED Regional Data from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-series-data`](../models/fred/geo-series-data.md) | 1e-05 / call | sync | GeoFRED Series Data from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-series-group`](../models/fred/geo-series-group.md) | 1e-05 / call | sync | GeoFRED Series Group from FRED. Returns the official FRED API response unchanged. |
| [`fred/geo-shapes-file`](../models/fred/geo-shapes-file.md) | 1e-05 / call | sync | GeoFRED Shape Files from FRED. Returns the official FRED API response unchanged. |
| [`fred/related-tags`](../models/fred/related-tags.md) | 1e-05 / call | sync | Get Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/release`](../models/fred/release.md) | 1e-05 / call | sync | Get Release from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-dates`](../models/fred/release-dates.md) | 1e-05 / call | sync | Get Release Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-related-tags`](../models/fred/release-related-tags.md) | 1e-05 / call | sync | Get Release Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-series`](../models/fred/release-series.md) | 1e-05 / call | sync | Get Release Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-sources`](../models/fred/release-sources.md) | 1e-05 / call | sync | Get Release Sources from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-tables`](../models/fred/release-tables.md) | 1e-05 / call | sync | Get Release Tables from FRED. Returns the official FRED API response unchanged. |
| [`fred/release-tags`](../models/fred/release-tags.md) | 1e-05 / call | sync | Get Release Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/releases`](../models/fred/releases.md) | 1e-05 / call | sync | Get Releases from FRED. Returns the official FRED API response unchanged. |
| [`fred/releases-dates`](../models/fred/releases-dates.md) | 1e-05 / call | sync | Get Releases Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/series`](../models/fred/series.md) | 1e-05 / call (free quota) | sync | Get Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-categories`](../models/fred/series-categories.md) | 1e-05 / call | sync | Get Series Categories from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-observations`](../models/fred/series-observations.md) | 1e-05 / call (free quota) | sync | Get Series Observations from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-release`](../models/fred/series-release.md) | 1e-05 / call | sync | Get Series Release from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search`](../models/fred/series-search.md) | 1e-05 / call (free quota) | sync | Search Series from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search-related-tags`](../models/fred/series-search-related-tags.md) | 1e-05 / call | sync | Search Series Related Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-search-tags`](../models/fred/series-search-tags.md) | 1e-05 / call | sync | Search Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-tags`](../models/fred/series-tags.md) | 1e-05 / call | sync | Get Series Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-updates`](../models/fred/series-updates.md) | 1e-05 / call | sync | Get Series Updates from FRED. Returns the official FRED API response unchanged. |
| [`fred/series-vintagedates`](../models/fred/series-vintagedates.md) | 1e-05 / call | sync | Get Series Vintage Dates from FRED. Returns the official FRED API response unchanged. |
| [`fred/source`](../models/fred/source.md) | 1e-05 / call | sync | Get Source from FRED. Returns the official FRED API response unchanged. |
| [`fred/source-releases`](../models/fred/source-releases.md) | 1e-05 / call | sync | Get Source Releases from FRED. Returns the official FRED API response unchanged. |
| [`fred/sources`](../models/fred/sources.md) | 1e-05 / call | sync | Get Sources from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags`](../models/fred/tags.md) | 1e-05 / call | sync | Get Tags from FRED. Returns the official FRED API response unchanged. |
| [`fred/tags-series`](../models/fred/tags-series.md) | 1e-05 / call | sync | Get Tags Series from FRED. Returns the official FRED API response unchanged. |
| [`fundable/deals`](../models/fundable/deals.md) | ~0.06 | async | Search and filter funding rounds by company, investor, and round details |
| [`fundable/industry-search`](../models/fundable/industry-search.md) | 0 | async | Search industries and super categories by name |
| [`fundable/location-search`](../models/fundable/location-search.md) | 0 | async | Search locations by name and optionally filter by type |
| [`g2/alternatives`](../models/g2/alternatives.md) | ~0.00085 | sync | List alternative software products ranked by G2 for a specified product slug or URL. |
| [`g2/categories`](../models/g2/categories.md) | 0.05 / call | async | Retrieve the full list of software categories and subcategories available on G2. Returns all categories with name,… |
| [`g2/category-products`](../models/g2/category-products.md) | 0.05 / call | async | List software products within a given G2 category. Returns products with name, slug, rating, and review count. |
| [`g2/compare`](../models/g2/compare.md) | ~0.00085 | sync | Get side-by-side comparison metrics for two software products on G2 using their slugs or page URLs. |
| [`g2/product-overview`](../models/g2/product-overview.md) | 0.01 / call | async | Retrieve product overview information for a given product slug, including name, description, rating, review count, and… |
| [`g2/product-reviews`](../models/g2/product-reviews.md) | ~0.0025 | sync | Pull G2 software reviews for any product: star rating, what reviewers like and dislike, problems solved, market… |
| [`g2/search-software`](../models/g2/search-software.md) | 0.02 / call | async | Full-text search over G2's software product catalog. Returns matching products with name, slug, rating, review count,… |
| [`g2/vendor`](../models/g2/vendor.md) | ~0.00213 | sync | Look up G2 seller profile information, overall ratings, and listed products using a vendor slug or URL. |
| [`gab/post`](../models/gab/post.md) | 0.002084 | sync | Get content, author information, media links, and engagement counts for an individual Gab post using its URL. |
| [`gab/profile`](../models/gab/profile.md) | 0.002084 | sync | Get public profile information and account statistics for a Gab user using their handle or profile URL. |
| [`gab/replies`](../models/gab/replies.md) | 0.002084–0.01042 | sync | List replies to a specific Gab post using its URL. |
| [`gab/user-posts`](../models/gab/user-posts.md) | 0.002084–0.01042 | sync | List timeline posts from a specific Gab user profile by username. Returns post text, timestamps, engagement metrics,… |
| [`georgia-sos/get-business`](../models/georgia-sos/get-business.md) | ~0.01 | sync | After search_businesses, with the business_id of a row, for the full registry record of one entity. |
| [`georgia-sos/get-filing-history`](../models/georgia-sos/get-filing-history.md) | ~0.01 | sync | With a business_id from search_businesses, to list an entity's filings and annual registrations. |
| [`georgia-sos/get-name-history`](../models/georgia-sos/get-name-history.md) | ~0.01 | sync | With a business_id from search_businesses, to see the entity's former names. |
| [`georgia-sos/search-businesses`](../models/georgia-sos/search-businesses.md) | ~0.01 | sync | Start here to find an entity's business_id and control number; use `get_business` for the full record. |
| [`georgia-sos/search-service-of-process`](../models/georgia-sos/search-service-of-process.md) | ~0.01 | sync | To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name. |
| [`georgia-sos/search-trademarks`](../models/georgia-sos/search-trademarks.md) | ~0.01 | sync | To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant. |
| [`getapp/blog-research`](../models/getapp/blog-research.md) | 0.01 / call | async | Retrieve blog posts and software research guides from GetApp's resources section. Returns all published posts with… |
| [`getapp/category-leaders`](../models/getapp/category-leaders.md) | 0.01 / call | async | Retrieve the category page data including top-ranked software products, buyers guide content, facets, and pagination… |
| [`getapp/compare-software`](../models/getapp/compare-software.md) | 0.01 / call | async | Compare two software products side-by-side, including features, pricing, reviews, pros/cons, and support options.… |
| [`getapp/list-categories`](../models/getapp/list-categories.md) | 0.01 / call | async | List all software categories available on GetApp, organized by group header. Returns category names, slugs, header… |
| [`getapp/list-software-by-category`](../models/getapp/list-software-by-category.md) | 0.01 / call | async | List software products in a specific category with pagination. Returns listings with ratings, reviews, pricing info,… |
| [`getapp/software-alternatives`](../models/getapp/software-alternatives.md) | 0.01 / call | async | Retrieve alternative software products for a given product, with detailed comparisons including ratings, pricing, and… |
| [`getapp/software-details`](../models/getapp/software-details.md) | 0.01 / call | async | Retrieve full details for a software product including description, ratings, reviews, features, integrations, pricing,… |
| [`getapp/software-integrations`](../models/getapp/software-integrations.md) | 0.01 / call | async | Retrieve integrations for a software product, including integration names, ratings, and review summaries. |
| [`getapp/software-pricing`](../models/getapp/software-pricing.md) | 0.01 / call | async | Retrieve detailed pricing plans for a software product, including plan names, starting prices, and feature lists per… |
| [`getapp/software-reviews`](../models/getapp/software-reviews.md) | 0.01 / call | async | Retrieve user reviews and rating breakdowns for a software product, including review snippets, individual reviews, and… |
| [`github/advisory`](../models/github/advisory.md) | ~0.01 | sync | One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or… |
| [`github/file`](../models/github/file.md) | ~0.002 | sync | The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com… |
| [`github/issue-comments`](../models/github/issue-comments.md) | ~0.0012 | sync | List the comments on a GitHub issue or pull request by its URL, oldest first, with each commenter's login, their… |
| [`github/issue-counts`](../models/github/issue-counts.md) | ~0.01 | sync | Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for… |
| [`github/labels`](../models/github/labels.md) | ~0.01 | sync | The labels defined in a repository (name, color, description, whether GitHub-default), one page of up to 100. |
| [`github/latest-release`](../models/github/latest-release.md) | ~0.01 | sync | The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag,… |
| [`github/malware-advisories`](../models/github/malware-advisories.md) | ~0.01 | sync | Malicious-package advisories from the GitHub Advisory Database (type malware), newest first by default: the package… |
| [`github/releases`](../models/github/releases.md) | ~0.01 | sync | One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with… |
| [`github/repo-advisories`](../models/github/repo-advisories.md) | ~0.01 | sync | Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of… |
| [`github/repository`](../models/github/repository.md) | ~0.0012 | sync | Fetch a GitHub repository's metadata by URL (stars, forks, language, topics, license, and timestamps). |
| [`github/repository-contributors`](../models/github/repository-contributors.md) | ~0.0012 | sync | List the people who have committed to a GitHub repository by repository URL, ordered by number of commits, with each… |
| [`github/repository-forks`](../models/github/repository-forks.md) | ~0.0012 | sync | List the forks of a GitHub repository by repository URL, with each fork's owner, description, stars, language and last… |
| [`github/repository-issues`](../models/github/repository-issues.md) | ~0.0012 | sync | List a GitHub repository's issues and pull requests by repository URL (GitHub lists pull requests as issues), with… |
| [`github/repository-readme`](../models/github/repository-readme.md) | ~0.0012 | sync | Get a GitHub repository's README by repository URL, as the Markdown text the maintainers wrote, with its file name,… |
| [`github/search-advisories`](../models/github/search-advisories.md) | ~0.01 | sync | Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by… |
| [`github/search-issues`](../models/github/search-issues.md) | ~0.0024 | sync | Search issues and pull requests across GitHub with GitHub's own search syntax (repo:, is:pr, is:issue, author:,… |
| [`github/search-repos`](../models/github/search-repos.md) | ~0.01 | sync | Search public GitHub repositories with GitHub's search syntax (free text plus qualifiers such as language:rust,… |
| [`github/search-users`](../models/github/search-users.md) | ~0.01 | sync | Search public GitHub users and organizations by free text (matched against login and name only) and qualifiers:… |
| [`github/trending-developers`](../models/github/trending-developers.md) | ~0.0012 | sync | List trending GitHub developers (rank, username, name, avatar, and their most popular repository), optionally filtered… |
| [`github/trending-repositories`](../models/github/trending-repositories.md) | ~0.0012 | sync | List GitHub Trending repositories (rank, stars, stars gained today, language, and description), filterable by language… |
| [`github/user`](../models/github/user.md) | ~0.0012 | sync | Fetch a GitHub user's public profile by handle (name, bio, company, location, followers, and repo counts). |
| [`github/user-activity`](../models/github/user-activity.md) | ~0.0012 | sync | List a GitHub user's public contribution activity by handle (grouped monthly summaries of commits, pull requests, and… |
| [`github/user-contributions`](../models/github/user-contributions.md) | ~0.0012 | sync | Fetch a GitHub user's contribution graph for a year (total contributions plus per-day counts and heatmap intensity). |
| [`github/user-followers`](../models/github/user-followers.md) | ~0.0012 | sync | List a GitHub user's followers by handle (each follower's login, type, avatar, and profile URL) with pagination. |
| [`github/user-following`](../models/github/user-following.md) | ~0.0012 | sync | List the GitHub users a given user follows by handle (each account's login, type, avatar, and profile URL) with… |
| [`github/user-pull-requests`](../models/github/user-pull-requests.md) | ~0.0012 | sync | List a GitHub user's public pull requests by handle (title, repository, state, creation date, and URL) with optional… |
| [`github/user-repositories`](../models/github/user-repositories.md) | ~0.0012 | sync | List a GitHub user's public repositories (name, description, language, stars, and forks) with sorting and cursor… |
| [`glassdoor/companies`](../models/glassdoor/companies.md) | 0.01 / call | sync | Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and… |
| [`glassdoor/jobs`](../models/glassdoor/jobs.md) | 0.01 / call | sync | Search Glassdoor job listings by keyword and location, with title, company, rating, salary estimate, location and… |
| [`glassdoor/reviews`](../models/glassdoor/reviews.md) | 0.01 / call | sync | Get employee reviews for a company on Glassdoor by company ID, with rating, pros, cons, job title, date and sub-ratings. |
| [`glassdoor/search-jobs`](../models/glassdoor/search-jobs.md) | ~0.01 | sync | Start here for job discovery and employer comparison by hiring activity. |
| [`glassdoor/suggest-employers`](../models/glassdoor/suggest-employers.md) | ~0.01 | sync | Resolve an employer name to its Glassdoor employer id, e.g. |
| [`glassdoor/suggest-keywords`](../models/glassdoor/suggest-keywords.md) | ~0.01 | sync | Normalize a free-text role to the job titles Glassdoor knows before search_jobs. |
| [`glassdoor/suggest-locations`](../models/glassdoor/suggest-locations.md) | ~0.01 | sync | Resolve a place name to a Glassdoor location id before search_jobs. |
| [`goodreads/author`](../models/goodreads/author.md) | ~0.01 | sync | Pass an author id or URL (book.authors[].author_id). |
| [`goodreads/author-books`](../models/goodreads/author-books.md) | ~0.01 | sync | An author's bibliography with ratings, most popular first. |
| [`goodreads/book`](../models/goodreads/book.md) | ~0.01 | sync | Ratings, genres, series and identifiers for one book. |
| [`goodreads/book-reviews`](../models/goodreads/book-reviews.md) | ~0.01 | sync | What readers say about a book beyond the average rating. |
| [`goodreads/choice-awards`](../models/goodreads/choice-awards.md) | ~0.01 | sync | Readers' book-of-the-year picks by genre. |
| [`goodreads/list-books`](../models/goodreads/list-books.md) | ~0.01 | sync | Community-voted book lists such as 'Best Books Ever' (list 1). |
| [`goodreads/quotes`](../models/goodreads/quotes.md) | ~0.01 | sync | Pass exactly one of `book` (id, URL or ISBN) or `author` (id or URL). |
| [`goodreads/search-books`](../models/goodreads/search-books.md) | ~0.01 | sync | Find the Goodreads book id for a title or author before calling book, book_reviews or quotes. |
| [`goodreads/series`](../models/goodreads/series.md) | ~0.01 | sync | Reading order and ratings across a series. |
| [`google-flights/autocomplete`](../models/google-flights/autocomplete.md) | 0.01 / call | sync | Get Google Flights airport and city suggestions for a partial place name, with IATA codes and location IDs. |
| [`google-flights/calendar`](../models/google-flights/calendar.md) | 0.01 / call | sync | Get the lowest Google Flights fare for each departure date in a range between two airports, for one-way or round trips. |
| [`google-flights/deals`](../models/google-flights/deals.md) | 0.01 / call | sync | Find discounted Google Flights fares from a departure airport, with destination, price, discount, dates and airline. |
| [`google-flights/search`](../models/google-flights/search.md) | 0.015 / call | sync | Google Flights itineraries for a route and date: airlines, times, stops, durations, prices and price insights. |
| [`google-hotels/autocomplete`](../models/google-hotels/autocomplete.md) | 0.01 / call | sync | Get Google Hotels destination and property suggestions for a partial name, with property tokens for hotel lookups. |
| [`google-hotels/photos`](../models/google-hotels/photos.md) | 0.01 / call | sync | Get photos of a hotel on Google Hotels by property token, with image URLs, categories and paging. |
| [`google-hotels/price-calendar`](../models/google-hotels/price-calendar.md) | 0.01 / call | sync | Get the nightly price of a hotel on Google Hotels for each date in a range, by property token and guest count. |
| [`google-hotels/reviews`](../models/google-hotels/reviews.md) | 0.01 / call | sync | Get guest reviews for a hotel on Google Hotels by property token, with rating, text, date, source and category filters. |
| [`google-hotels/search`](../models/google-hotels/search.md) | 0.015 / call | sync | Google Hotels results for a destination and stay dates: hotels, nightly rates, ratings, amenities and offers. |
| [`google-maps/autocomplete`](../models/google-maps/autocomplete.md) | 0.01 / call | sync | Get Google Maps search box suggestions for a partial query near a location, with place names, addresses and place IDs. |
| [`google-maps/contributor-reviews`](../models/google-maps/contributor-reviews.md) | 0.00015 / call | async | Get up to 200 reviews written by one Google Maps contributor. |
| [`google-maps/directions`](../models/google-maps/directions.md) | 0.01 / call | sync | Get Google Maps directions between two places by car, transit, walking, cycling or flight, with routes, distance,… |
| [`google-maps/photo-metadata`](../models/google-maps/photo-metadata.md) | 0.00015 / call | sync | Contributor, place, coordinates, type and date of one Google Maps photo by its data ID. |
| [`google-maps/photos`](../models/google-maps/photos.md) | 0.01 / call | sync | Get photos of a Google Maps place by data ID, with image URLs, categories and paging. |
| [`google-maps/posts`](../models/google-maps/posts.md) | 0.01 / call | sync | Get the owner posts and updates published on a Google Maps place by data ID, with text, images, date and links. |
| [`google-maps/reviews`](../models/google-maps/reviews.md) | 0.00015 / call | async | Get Google Maps reviews for one place with sorting, filtering, and paging. |
| [`google-maps/search`](../models/google-maps/search.md) | 0.01 / call | sync | Search places on Google Maps by keyword around a location, with name, rating, reviews, address, hours, phone, website,… |
| [`google-play/apps`](../models/google-play/apps.md) | 0.00015 / call | sync | Search Google Play apps by keyword or browse categories and top charts, with rating, price and developer. |
| [`google-play/books`](../models/google-play/books.md) | 0.00015 / call | sync | Search Google Play ebooks and audiobooks by keyword or browse categories and charts. |
| [`google-play/games`](../models/google-play/games.md) | 0.00015 / call | sync | Search Google Play games by keyword or browse game categories and top charts. |
| [`google-play/movies`](../models/google-play/movies.md) | 0.00015 / call | async | Search or browse movies, TV shows, episodes, categories, and charts on Google Play. |
| [`google-play/product`](../models/google-play/product.md) | 0.00015 / call | sync | Details of a Google Play app, game, ebook, audiobook or movie by product ID: rating, downloads, price, developer and… |
| [`google-play/reviews`](../models/google-play/reviews.md) | 0.00015 / call (free quota) | async | Get Google Play reviews for a product with rating, sort, platform, and paging. |
| [`google-shopping/immersive-product`](../models/google-shopping/immersive-product.md) | 0.01 / call | sync | Get the full Google Shopping product view by page token: specifications, ratings, reviews and offers from each store… |

Page 10 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-9.md) · [Next page](api-11.md)
