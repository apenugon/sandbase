# SandBase data APIs · `georgia-sos/get-filing-history` to `google/related-questions`

Page 12 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-11.md) · [Next page](api-13.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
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
| [`github/commit-detail`](../models/github/commit-detail.md) | example: 0.001188 | sync | Get detailed metadata and file statistics for a specific GitHub commit using a commit URL or a repository identifier… |
| [`github/discussion-detail`](../models/github/discussion-detail.md) | example: 0.001 | sync | Get detailed information, body text, and initial replies for a GitHub discussion using its URL or repository and… |
| [`github/file`](../models/github/file.md) | ~0.002 | sync | The text of one file in a public GitHub repository at a branch, tag or commit, given as a raw.githubusercontent.com… |
| [`github/issue-comments`](../models/github/issue-comments.md) | ~0.0012 | sync | List the comments on a GitHub issue or pull request by its URL, oldest first, with each commenter's login, their… |
| [`github/issue-counts`](../models/github/issue-counts.md) | ~0.01 | sync | Exact issue counts for a repository (pull requests excluded, unlike the repository's open_issues_count): the total for… |
| [`github/labels`](../models/github/labels.md) | ~0.01 | sync | The labels defined in a repository (name, color, description, whether GitHub-default), one page of up to 100. |
| [`github/latest-release`](../models/github/latest-release.md) | ~0.01 | sync | The latest published, non-prerelease, non-draft release of a repository with its release notes (Markdown body), tag,… |
| [`github/malware-advisories`](../models/github/malware-advisories.md) | ~0.01 | sync | Malicious-package advisories from the GitHub Advisory Database (type malware), newest first by default: the package… |
| [`github/mcp-servers`](../models/github/mcp-servers.md) | example: 0.045 | sync | List Model Context Protocol (MCP) servers cataloged in the GitHub registry using cursor-based page tokens. |
| [`github/org-members`](../models/github/org-members.md) | example: 0.016791 | sync | List public members of a GitHub organization using an organization name or profile URL. |
| [`github/pull-detail`](../models/github/pull-detail.md) | example: 0.001188 | sync | Get detailed metadata for a GitHub pull request using its URL or repository path and number. |
| [`github/releases`](../models/github/releases.md) | ~0.01 | sync | One page of a repository's releases, newest first, including pre-releases and drafts visible to the public, each with… |
| [`github/repo-advisories`](../models/github/repo-advisories.md) | ~0.01 | sync | Published security advisories of one GitHub repository (its Security > Advisories tab) by owner/name or URL, or one of… |
| [`github/repository`](../models/github/repository.md) | ~0.0012 | sync | Fetch a GitHub repository's metadata by URL (stars, forks, language, topics, license, and timestamps). |
| [`github/repository-commits`](../models/github/repository-commits.md) | examples: 0.036–0.144 | sync | List commit history for a GitHub repository URL or owner/repo string, ordered newest first. |
| [`github/repository-contributors`](../models/github/repository-contributors.md) | ~0.0012 | sync | List the people who have committed to a GitHub repository by repository URL, ordered by number of commits, with each… |
| [`github/repository-discussions`](../models/github/repository-discussions.md) | example: 0.06 | sync | List discussions from a GitHub repository, with optional category filtering and pagination support. |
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
| [`github/workflow-runs`](../models/github/workflow-runs.md) | example: 0.045 | sync | List GitHub Actions workflow runs for a repository, ordered with newest runs first. Requires a public repository URL… |
| [`glassdoor/companies`](../models/glassdoor/companies.md) | 0.01 / call | sync | Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and… |
| [`glassdoor/interviews`](../models/glassdoor/interviews.md) | examples: 0.002084–0.02084 | sync | List candidate interview experiences, questions, and hiring outcomes for an employer using a Glassdoor company URL.… |
| [`glassdoor/jobs`](../models/glassdoor/jobs.md) | 0.01 / call | sync | Search Glassdoor job listings by keyword and location, with title, company, rating, salary estimate, location and… |
| [`glassdoor/profile`](../models/glassdoor/profile.md) | example: 0.002084 | sync | Look up company profiles, industry categories, competitor lists, and platform section links using a Glassdoor company… |
| [`glassdoor/reviews`](../models/glassdoor/reviews.md) | 0.01 / call | sync | Get employee reviews for a company on Glassdoor by company ID, with rating, pros, cons, job title, date and sub-ratings. |
| [`glassdoor/salaries`](../models/glassdoor/salaries.md) | examples: 0.002084–0.02084 | sync | List role-based compensation statistics and salary ranges for an organization using its Glassdoor profile URL. |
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
| [`google-maps/order-providers`](../models/google-maps/order-providers.md) | 0.01 / call | sync | Get online delivery and pickup ordering options for Google Maps locations using a Knowledge Graph ID. |
| [`google-maps/photo-metadata`](../models/google-maps/photo-metadata.md) | 0.00015 / call | sync | Contributor, place, coordinates, type and date of one Google Maps photo by its data ID. |
| [`google-maps/photos`](../models/google-maps/photos.md) | 0.01 / call | sync | Get photos of a Google Maps place by data ID, with image URLs, categories and paging. |
| [`google-maps/posts`](../models/google-maps/posts.md) | 0.01 / call | sync | Get the owner posts and updates published on a Google Maps place by data ID, with text, images, date and links. |
| [`google-maps/reviews`](../models/google-maps/reviews.md) | 0.00015 / call | async | Get Google Maps reviews for one place with sorting, filtering, and paging. |
| [`google-maps/reviews-profile`](../models/google-maps/reviews-profile.md) | example: 0.002084 | sync | Retrieve comprehensive business details, ratings, review summaries, and preview reviews from a Google Maps place URL. |
| [`google-maps/search`](../models/google-maps/search.md) | 0.01 / call | sync | Search places on Google Maps by keyword around a location, with name, rating, reviews, address, hours, phone, website,… |
| [`google-maps/traffic`](../models/google-maps/traffic.md) | 0.01 / call | sync | List real-time road incidents such as crashes, road closures, and construction zones within a specified geographic… |
| [`google-news/article-link`](../models/google-news/article-link.md) | example: 0.001 | sync | Look up the original news website link and domain behind a Google News article URL. |
| [`google-news/breaking-news`](../models/google-news/breaking-news.md) | example: 0.009584 | sync | List breaking news articles across multiple topics combined into a single chronological feed. Filter results by… |
| [`google-news/editions`](../models/google-news/editions.md) | example: 0.0045 | sync | List supported country and language edition pairs alongside available topics for Google News. |
| [`google-news/entity-news`](../models/google-news/entity-news.md) | example: 0.009584 | sync | List Google News articles about a specific person, company, or location using a Google entity ID. Filter stories by… |
| [`google-news/local-news`](../models/google-news/local-news.md) | example: 0.024 | sync | List local news stories from Google News for a specific city, state, or region. It takes a location name along with… |
| [`google-news/publication-news`](../models/google-news/publication-news.md) | example: 0.009584 | sync | List recent news articles from a specific media domain, filtered by keyword, edition, and time window. |
| [`google-news/story-coverage`](../models/google-news/story-coverage.md) | example: 0.009584 | sync | List news articles from multiple media outlets covering a specific story using its story identifier or link. |
| [`google-news/top-headlines`](../models/google-news/top-headlines.md) | example: 0.009584 | sync | List current top stories from the Google News home page for a designated country and language edition. |
| [`google-news/topic-sections`](../models/google-news/topic-sections.md) | example: 0.0045 | sync | List the sections available under a specific Google News topic. Provide either a standard topic name or a unique topic… |
| [`google-news/topics`](../models/google-news/topics.md) | example: 0.0045 | sync | Lists the active news sections, standard topic categories, and featured story identifiers from a specific Google News… |
| [`google-play/app-data-safety`](../models/google-play/app-data-safety.md) | example: 0.004791 | sync | Get the declared data safety disclosures, privacy policies, and developer contact details for an Android application… |
| [`google-play/app-permissions`](../models/google-play/app-permissions.md) | example: 0.004791 | sync | Look up the permissions requested by any Android app on Google Play using its package name. Returns grouped access… |
| [`google-play/apps`](../models/google-play/apps.md) | 0.00015 / call | sync | Search Google Play apps by keyword or browse categories and top charts, with rating, price and developer. |
| [`google-play/autocomplete`](../models/google-play/autocomplete.md) | 0.01 / call | sync | Get autocomplete query suggestions from the Google Play Store search box based on a partial or full search term. |
| [`google-play/book-author`](../models/google-play/book-author.md) | example: 0.009 | sync | Get profile details, biography, and a catalog of titles for a Google Play Books author using an author ID or profile… |
| [`google-play/book-categories`](../models/google-play/book-categories.md) | example: 0.0045 | sync | List book categories and subcategories on Google Play for a specified country and language. |
| [`google-play/books`](../models/google-play/books.md) | 0.00015 / call | sync | Search Google Play ebooks and audiobooks by keyword or browse categories and charts. |
| [`google-play/bulk-metrics`](../models/google-play/bulk-metrics.md) | example: 0.017271 | sync | Get keyword performance metrics and shared ranking keywords for multiple Google Play apps using package names. |
| [`google-play/competitors`](../models/google-play/competitors.md) | example: 0.017271 | sync | List competitor application package IDs and keyword overlap metrics for a specified Android app in the US Google Play… |
| [`google-play/developer-apps`](../models/google-play/developer-apps.md) | example: 0.003583 | sync | List all Google Play applications released by a specific developer using their numeric developer ID or exact store name. |
| [`google-play/games`](../models/google-play/games.md) | 0.00015 / call | sync | Search Google Play games by keyword or browse game categories and top charts. |
| [`google-play/keyword-intersection`](../models/google-play/keyword-intersection.md) | example: 0.017271 | sync | List search keywords that multiple Android apps rank for simultaneously in the US Google Play store. Provide between… |
| [`google-play/keywords-for-app`](../models/google-play/keywords-for-app.md) | example: 0.017271 | sync | Get search keyword rankings for an Android application in the Google Play US store using its package name or store URL. |
| [`google-play/movies`](../models/google-play/movies.md) | 0.00015 / call | async | Search or browse movies, TV shows, episodes, categories, and charts on Google Play. |
| [`google-play/product`](../models/google-play/product.md) | 0.00015 / call | sync | Details of a Google Play app, game, ebook, audiobook or movie by product ID: rating, downloads, price, developer and… |
| [`google-play/reviews`](../models/google-play/reviews.md) | 0.00015 / call (free quota) | async | Get Google Play reviews for a product with rating, sort, platform, and paging. |
| [`google-play/search-suggest`](../models/google-play/search-suggest.md) | example: 0.011 | sync | Get autocomplete suggestions and search rankings from the Google Play search box for a partial query. Returns… |
| [`google-play/similar-apps`](../models/google-play/similar-apps.md) | example: 0.004791 | sync | List applications that Google Play suggests as similar to a given Android app package. |
| [`google-shopping/immersive-product`](../models/google-shopping/immersive-product.md) | 0.01 / call | sync | Get the full Google Shopping product view by page token: specifications, ratings, reviews and offers from each store… |
| [`google-shopping/product`](../models/google-shopping/product.md) | 0.00015 / call | sync | One Google Shopping product's merchant offers, prices, specifications, reviews and related products. |
| [`google-shopping/search`](../models/google-shopping/search.md) | 0.015 / call | async | Search Google Shopping by keyword: product title, price, old price, store, rating, reviews, delivery and product ID,… |
| [`google/ads`](../models/google/ads.md) | 0.01 / call | sync | Get the paid ads Google shows for a query in a location, with advertiser, headline, description, displayed link,… |
| [`google/ads-transparency`](../models/google/ads-transparency.md) | 0.015 / call | sync | Ads an advertiser is running on Google, from the Ads Transparency Center: creatives, formats, first and last shown… |
| [`google/ads-transparency-ad-detail`](../models/google/ads-transparency-ad-detail.md) | example: 0.002396 | sync | Get detailed metadata, geographic reach, targeting criteria, and creative assets for a specific advertisement from the… |
| [`google/ads-transparency-ad-details`](../models/google/ads-transparency-ad-details.md) | ~0.0012 | sync | Look up details for a single ad from the Google Ads Transparency Center using its URL. Returns ad formats, run dates,… |
| [`google/ads-transparency-advertiser-detail`](../models/google/ads-transparency-advertiser-detail.md) | example: 0.002396 | sync | Look up full profile details, verification status, and annual ad volume estimates for an advertiser on Google's Ads… |
| [`google/ads-transparency-advertiser-search`](../models/google/ads-transparency-advertiser-search.md) | ~0.0012 | sync | Search the Google Ads Transparency Center by company name or keyword. Returns matching advertiser identifiers, entity… |
| [`google/ads-transparency-political-ads`](../models/google/ads-transparency-political-ads.md) | example: 0.011 | sync | List election and political ads from the Google Ads Transparency Center for specified regions, advertisers, or… |
| [`google/ads-transparency-political-stats`](../models/google/ads-transparency-political-stats.md) | example: 0.009 | sync | Get aggregate political and election ad metrics across specified regions, including total spend, format breakdowns,… |
| [`google/ads-transparency-removed-ad-detail`](../models/google/ads-transparency-removed-ad-detail.md) | example: 0.025001 | sync | Look up enforcement and targeting details for an ad taken down from Google Ads using its ad identifier or URL. |
| [`google/ads-transparency-removed-ads`](../models/google/ads-transparency-removed-ads.md) | example: 0.118791 | sync | List ads taken down by Google for violating advertising policies, ordered from newest to oldest. Provide an optional… |
| [`google/ads-transparency-search-suggest`](../models/google/ads-transparency-search-suggest.md) | example: 0.0045 | sync | Search for advertiser and domain suggestions from the Google Ads Transparency Center using a keyword query. |
| [`google/ai-mode`](../models/google/ai-mode.md) | ~0.002 | sync | Ask Google AI Mode a prompt and receive the cited answer it generates. AI Mode composes the answer at search time, so… |
| [`google/ai-overview`](../models/google/ai-overview.md) | ~0.0015 | sync | Ask Google Search a prompt and receive the AI Overview it generated for that scrape, with every source Google listed.… |
| [`google/autocomplete`](../models/google/autocomplete.md) | 0.01 / call | sync | Get Google search box suggestions for a partial query, localized by country and language. |
| [`google/books`](../models/google/books.md) | 0.01 / call | sync | Search Google Books by keyword and get titles, authors, snippets, publication info and preview links. |
| [`google/events`](../models/google/events.md) | 0.01 / call | sync | Search events listed on Google by keyword and place, with title, date, venue, address, ticket links and thumbnails. |
| [`google/finance`](../models/google/finance.md) | 0.01 / call | sync | Get a Google Finance quote page for a ticker such as GOOGL:NASDAQ: price, movement, key stats, financials, news and… |
| [`google/finance-autocomplete`](../models/google/finance-autocomplete.md) | 0.01 / call | sync | Get Google Finance ticker suggestions for a partial company name or symbol, with exchange and instrument type. |
| [`google/finance-markets`](../models/google/finance-markets.md) | 0.01 / call | sync | List Google Finance market movers and overviews such as indexes, most active, gainers, losers, crypto and currencies,… |
| [`google/forums`](../models/google/forums.md) | 0.01 / call | sync | Get Google's Forums results for a query: discussion threads from Reddit, Quora and other forums with title, snippet,… |
| [`google/gemini-answer`](../models/google/gemini-answer.md) | 0.01 / call | sync | Get the answer Google Gemini gives for a question in the Gemini web app, with answer text, cited sources and a token… |
| [`google/images`](../models/google/images.md) | ~0.00085 | sync | Run a Google Images search and get structured results: image URLs, dimensions, titles, and source pages. |
| [`google/jobs`](../models/google/jobs.md) | 0.01 / call | sync | Search job listings aggregated by Google Jobs with title, company, location, posting date, salary and apply links,… |
| [`google/lens`](../models/google/lens.md) | ~0.00085 | sync | Reverse image search: find web pages and visual matches for an image URL. |
| [`google/local`](../models/google/local.md) | 0.01 / call | sync | Search local businesses on Google by keyword and location, with name, rating, reviews, address, hours, phone and place… |
| [`google/news`](../models/google/news.md) | 0.01 / call | sync | Search Google News by keyword, topic or publication and get headlines with source, date, thumbnail and story clusters,… |
| [`google/patent-details`](../models/google/patent-details.md) | 0.01 / call | sync | Get a Google Patents record by patent ID with title, abstract, claims, inventors, assignees, dates, classifications,… |
| [`google/patents`](../models/google/patents.md) | ~0.00085 | sync | Search Google Patents with title, patent number, inventor, assignee, key dates, and PDF link. |
| [`google/places-sites`](../models/google/places-sites.md) | 0.01 / call | sync | Retrieve directories, guides, and place comparison results from the Google Places sites tab for a target search query. |
| [`google/related-questions`](../models/google/related-questions.md) | 0.01 / call | sync | Retrieve additional People Also Ask questions from Google search results using a continuation token. |

Page 12 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-11.md) · [Next page](api-13.md)
