# SandBase data APIs · `douyin/xingtu/kol-touch-distribution-v1` to `facebook/post`

Page 8 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-7.md) · [Next page](api-9.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`douyin/xingtu/kol-touch-distribution-v1`](../models/douyin/xingtu/kol-touch-distribution-v1.md) | 0.02 / call | sync | Returns touch distribution data for a Douyin Xingtu creator using their unique KOL identifier. Helps evaluate audience… |
| [`douyin/xingtu/kol-video-performance-v1`](../models/douyin/xingtu/kol-video-performance-v1.md) | 0.02 / call | sync | Get a Douyin KOL's video performance from XingTu: interaction and play benchmarks versus peers, plus recent videos… |
| [`douyin/xingtu/kol-xingtu-index-v1`](../models/douyin/xingtu/kol-xingtu-index-v1.md) | 0.02 / call | sync | Returns Xingtu index metrics for a specific Douyin creator based on their KOL identifier. Useful for tracking creator… |
| [`douyin/xingtu/search-kol-v2`](../models/douyin/xingtu/search-kol-v2.md) | 0.02 / call | sync | Searches Douyin Xingtu creators by keyword, content tags, and follower count ranges. Returns creator identifiers, task… |
| [`douyin/xingtu/sign-image`](../models/douyin/xingtu/sign-image.md) | 0.001 / call | sync | Resolves encrypted Xingtu image URIs into accessible image URLs. Callers can specify preferred image formats such as… |
| [`douyin/xingtu/xingtu-kolid-by-sec-user-id`](../models/douyin/xingtu/xingtu-kolid-by-sec-user-id.md) | 0.001 / call | sync | Convert a Douyin user's sec_user_id into the XingTu kolId used by the XingTu KOL profile, price, fan portrait and… |
| [`douyin/xingtu/xingtu-kolid-by-uid`](../models/douyin/xingtu/xingtu-kolid-by-uid.md) | 0.001 / call | sync | Returns the XingTu creator identifier, nickname, tag, and performance metrics for a specific Douyin account using… |
| [`douyin/xingtu/xingtu-kolid-by-unique-id`](../models/douyin/xingtu/xingtu-kolid-by-unique-id.md) | 0.001 / call | sync | Returns a Douyin XingTu KOL identifier and profile summary for a given account unique identifier. Useful for mapping… |
| [`douyu/live-categories`](../models/douyu/live-categories.md) | 0.0045 | sync | List Douyu live streaming categories or search for specific categories with a keyword. Returns category codes, display… |
| [`douyu/live-rooms`](../models/douyu/live-rooms.md) | 0.120063 | sync | List active live streaming rooms within a specific Douyu category using its code, number, or name. |
| [`douyu/room-detail`](../models/douyu/room-detail.md) | 0.001249 | sync | Get live stream information for a specific Douyu channel using a room ID or room link. |
| [`dribbble/jobs`](../models/dribbble/jobs.md) | 0.088355 | sync | List currently open design jobs on Dribbble with optional filtering by title, company, or location. |
| [`dribbble/profile`](../models/dribbble/profile.md) | 0.005396 | sync | Fetch public account details, professional status, and listed skills for a specific Dribbble user handle. |
| [`dribbble/search`](../models/dribbble/search.md) | 0.002084–0.008336 | sync | Search Dribbble for designers and creative agencies using keywords, locations, categories, and budget criteria. |
| [`dribbble/services`](../models/dribbble/services.md) | 0.032688 | sync | List design and development services available on Dribbble with optional category filtering. |
| [`dribbble/shots`](../models/dribbble/shots.md) | 0.002084–0.006252 | sync | Search design shots on Dribbble using keywords to retrieve project previews, designer information, and engagement… |
| [`dribbble/showcase`](../models/dribbble/showcase.md) | 0.162 | sync | List featured design shots from the Dribbble designer directory, optionally filtered by designer location. |
| [`dribbble/user-services`](../models/dribbble/user-services.md) | 0.008166 | sync | List all services offered by a specific Dribbble designer, including pricing text, turnaround times, and preview… |
| [`dribbble/user-shots`](../models/dribbble/user-shots.md) | 0.028791 | sync | Get recent shots from a Dribbble designer profile using their username or profile link. |
| [`duckduckgo/ai-chat`](../models/duckduckgo/ai-chat.md) | 0.01 / call | sync | Get the answer DuckDuckGo's Duck.ai chat gives for a question with a chosen chat model, with answer text and a token… |
| [`duckduckgo/images`](../models/duckduckgo/images.md) | 0.01 / call | sync | Search DuckDuckGo Images by keyword with size, color, type and layout filters, returning image URLs, thumbnails,… |
| [`duckduckgo/maps`](../models/duckduckgo/maps.md) | 0.00015 / call (free quota) | async | Search DuckDuckGo Maps for places inside a viewport rectangle or around a center. |
| [`duckduckgo/news`](../models/duckduckgo/news.md) | 0.015 / call | sync | DuckDuckGo News results for a keyword: headline, source, date, snippet and link. |
| [`duckduckgo/search`](../models/duckduckgo/search.md) | 0.015 / call | sync | DuckDuckGo organic search results for a keyword, with region and safe-search options. |
| [`duckduckgo/shopping`](../models/duckduckgo/shopping.md) | 0.01 / call | sync | Search DuckDuckGo Shopping by keyword and get product listings with title, price, merchant, rating and link, by region. |
| [`eastmoney/community-posts`](../models/eastmoney/community-posts.md) | 0.03 / call | sync | Get stock community discussion posts from EastMoney's Guba forum related to the stock screening topic (znxg). Returns… |
| [`eastmoney/filter-conditions`](../models/eastmoney/filter-conditions.md) | 0.03 / call | sync | Get the full hierarchical tree of filter conditions available for stock or fund screening. Returns all categories (范围,… |
| [`eastmoney/filter-conditions-fundamentals`](../models/eastmoney/filter-conditions-fundamentals.md) | 0.03 / call | sync | Get filter conditions related to fundamentals: valuation (PE, PB), per-share metrics (EPS, BPS), profitability (ROE,… |
| [`eastmoney/filter-conditions-news`](../models/eastmoney/filter-conditions-news.md) | 0.03 / call | sync | Get filter conditions related to news and events: major announcements (限售解禁, 定向增发, 资产重组), institutional attention (调研,… |
| [`eastmoney/filter-conditions-popularity`](../models/eastmoney/filter-conditions-popularity.md) | 0.03 / call | sync | Get filter conditions related to popularity ranking (股吧人气排名, 粉丝占比) and limit-up (涨停) status including 首板, 连板, and… |
| [`eastmoney/filter-conditions-range`](../models/eastmoney/filter-conditions-range.md) | 0.03 / call | sync | Get filter conditions related to listing scope and range: market type (沪市/深市/创业板/科创板/北交所), listing time, concepts, and… |
| [`eastmoney/filter-conditions-technical`](../models/eastmoney/filter-conditions-technical.md) | 0.03 / call | sync | Get filter conditions related to technical analysis and K-line patterns: MACD (golden/death cross, divergence), KDJ,… |
| [`eastmoney/hot-conditions`](../models/eastmoney/hot-conditions.md) | 0.03 / call | sync | Get curated hot screening conditions that are currently trending on EastMoney's stock screener. Each condition… |
| [`eastmoney/real-time-hot-queries`](../models/eastmoney/real-time-hot-queries.md) | 0.03 / call | sync | Get real-time hot search query recommendations from the platform. Recommendations are popular screening queries users… |
| [`eastmoney/screen-stocks`](../models/eastmoney/screen-stocks.md) | 0.03 / call | sync | Search for stocks using natural language or filter conditions on EastMoney's AI stock screener. Accepts Chinese or… |
| [`eastmoney/stock-detail`](../models/eastmoney/stock-detail.md) | 0.03 / call | sync | Get details for a specific stock by searching its code through the AI stock screener. Returns the stock's market data… |
| [`ebay/accepted-offers`](../models/ebay/accepted-offers.md) | ~0.003 | sync | Retrieve completed eBay sales and accepted Best Offer amounts for a search keyword. |
| [`ebay/product`](../models/ebay/product.md) | 0.015 / call | async | Get an eBay product by product ID: title, price, condition, quantity sold, item specifics, media, shipping, returns… |
| [`ebay/product-reviews`](../models/ebay/product-reviews.md) | ~0.00085 | sync | List customer reviews, rating breakdowns, and aggregate scores for an eBay catalog item using its product identifier. |
| [`ebay/search`](../models/ebay/search.md) | 0.015 / call | async | Search eBay listings by keyword with price, condition, shipping, bids, time left and seller, plus condition, format,… |
| [`ebay/seller-feedback`](../models/ebay/seller-feedback.md) | ~0.00085 | sync | Look up feedback comments, detailed seller ratings, and historical score metrics for an eBay seller by username. |
| [`ebay/seller-listings`](../models/ebay/seller-listings.md) | ~0.00213 | sync | List active items offered by an eBay seller using their username, returning item details, prices, conditions, and… |
| [`ebay/sold-listings`](../models/ebay/sold-listings.md) | ~0.003 | sync | Retrieve recently sold eBay listings for any keyword with optional price-range, condition, category, sold-date, and… |
| [`ecb/fx-rates`](../models/ecb/fx-rates.md) | ~0.01 | sync | Official ECB EUR exchange rates (e.g. |
| [`ecb/search-dataflows`](../models/ecb/search-dataflows.md) | ~0.01 | sync | Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series. |
| [`ecb/series`](../models/ecb/series.md) | ~0.01 | sync | Euro area statistics from the ECB: €STR (EST B.EU000A2X2A25.WT), key ECB interest rates (FM B.U2.EUR.4F.KR.MRR_FR.LEV,… |
| [`edinet/documents`](../models/edinet/documents.md) | ~1e-05 | sync | List the corporate disclosure documents filed with Japan's EDINET on a given date, with document ID, filer, document… |
| [`eodhd/calendar-earnings`](../models/eodhd/calendar-earnings.md) | ~0.2 | sync | Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate,… |
| [`eodhd/calendar-ipos`](../models/eodhd/calendar-ipos.md) | ~0.2 | sync | List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price,… |
| [`eodhd/corporate-actions-dividends`](../models/eodhd/corporate-actions-dividends.md) | ~0.2 | sync | List dividends paid by one stock or fund: ex-date, declaration, record and payment dates, adjusted and unadjusted… |
| [`eodhd/corporate-actions-splits`](../models/eodhd/corporate-actions-splits.md) | ~0.2 | sync | List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio. |
| [`eodhd/exchanges-list`](../models/eodhd/exchanges-list.md) | ~0.2 | sync | List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country,… |
| [`eodhd/exchanges-symbols`](../models/eodhd/exchanges-symbols.md) | ~0.2 | sync | List every active or delisted ticker on one exchange, or check whether specific codes are covered there with symbols. |
| [`eodhd/fundamentals-company`](../models/eodhd/fundamentals-company.md) | ~0.2 | sync | Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC… |
| [`eodhd/prices-eod`](../models/eodhd/prices-eod.md) | ~0.2 | sync | Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund,… |
| [`eodhd/symbols-search`](../models/eodhd/symbols-search.md) | ~0.2 | sync | Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN,… |
| [`epic-games/browse-discounted-games`](../models/epic-games/browse-discounted-games.md) | 0.03 / call | sync | Browses the Epic Games Store catalog filtered to discounted games only (priceTier=tierDiscounted). Supports the same… |
| [`epic-games/browse-games`](../models/epic-games/browse-games.md) | 0.03 / call | sync | Browses the Epic Games Store catalog with optional filtering and sorting. Returns paginated results with total count.… |
| [`epic-games/discover-something-new`](../models/epic-games/discover-something-new.md) | 0.03 / call | sync | Returns games from the Discover Something New section on the Epic Games Store homepage. These are recently highlighted… |
| [`epic-games/free-games`](../models/epic-games/free-games.md) | 0.03 / call | sync | Returns all currently free and upcoming free games from the Epic Games Store free games promotion page. Each game… |
| [`epic-games/free-games-coming-soon`](../models/epic-games/free-games-coming-soon.md) | 0.03 / call | sync | Returns only games labeled COMING SOON from the Epic Games Store free games section. Filters out currently free games.… |
| [`epic-games/free-games-now`](../models/epic-games/free-games-now.md) | 0.03 / call | sync | Returns only games currently labeled FREE NOW from the Epic Games Store free games section. Filters out upcoming free… |
| [`epic-games/game-details`](../models/epic-games/game-details.md) | 0.03 / call | sync | Fetches full details for a specific game on the Epic Games Store by its URL slug. Returns description, pricing,… |
| [`epic-games/homepage-featured`](../models/epic-games/homepage-featured.md) | 0.03 / call | sync | Returns the hero/featured carousel items from the Epic Games Store homepage, including featured games, sales, and… |
| [`epic-games/news`](../models/epic-games/news.md) | 0.03 / call | sync | Returns recent news articles and blog posts from the Epic Games Store news section. Each article includes title,… |
| [`epic-games/popular-genres`](../models/epic-games/popular-genres.md) | 0.03 / call | sync | Returns popular game genre categories from the Epic Games Store browse page, including genre names, slugs, and… |
| [`epic-games/search-games`](../models/epic-games/search-games.md) | 0.03 / call | sync | Searches for games by keyword in the Epic Games Store catalog. Returns up to 20 matching results sorted by relevancy. |
| [`epic-games/top-new-releases`](../models/epic-games/top-new-releases.md) | 0.03 / call | sync | Returns games from the Top New Releases section on the Epic Games Store homepage. These are recently released titles… |
| [`espn/athlete-gamelog`](../models/espn/athlete-gamelog.md) | 0.06 / call | sync | Get game-by-game stats for an athlete with monthly breakdowns, totals, and averages. Stats labels are sport-specific.… |
| [`espn/athlete-overview`](../models/espn/athlete-overview.md) | 0.03 / call | sync | Get comprehensive athlete data including season/career stats, fantasy projections, recent news, awards, and expert… |
| [`espn/athlete-profile`](../models/espn/athlete-profile.md) | 0.03 / call | sync | Get detailed athlete profile including biographical info, team, injuries, contracts, and status. Returns physical… |
| [`espn/boxscore`](../models/espn/boxscore.md) | ~0.01 | sync | Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds,… |
| [`espn/event`](../models/espn/event.md) | ~0.01 | sync | Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions,… |
| [`espn/futures`](../models/espn/futures.md) | ~0.01 | sync | Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win… |
| [`espn/injuries`](../models/espn/injuries.md) | ~0.01 | sync | Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs,… |
| [`espn/leaders`](../models/espn/leaders.md) | ~0.01 | sync | Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past… |
| [`espn/leagues`](../models/espn/leagues.md) | ~0.01 | sync | Start here to discover `sport` and `league` slugs before calling scoreboard, teams, standings or search. |
| [`espn/news`](../models/espn/news.md) | 0.03 / call | sync | Get latest news articles and headlines for a specific league. Returns articles with full metadata including… |
| [`espn/player`](../models/espn/player.md) | ~0.01 | sync | Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search. |
| [`espn/player-season-stats`](../models/espn/player-season-stats.md) | ~0.01 | sync | Read a football (soccer) player's season line in one competition (appearances, minutes, goals, assists, shots, cards,… |
| [`espn/power-index`](../models/espn/power-index.md) | ~0.01 | sync | Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title… |
| [`espn/roster`](../models/espn/roster.md) | ~0.01 | sync | Get athlete_id values and roster details for a team; feed athlete_id to `player`. |
| [`espn/scoreboard`](../models/espn/scoreboard.md) | 0.03 / call | sync | Get live scores, final results, and upcoming fixtures for any supported league. |
| [`espn/search`](../models/espn/search.md) | 0.06 / call | sync | Search for athletes and teams across all sports. Returns matching results with IDs for use in other endpoints. When… |
| [`espn/search-news`](../models/espn/search-news.md) | 0.03 / call | sync | Search ESPN news articles about a topic within a league using the site's article search. |
| [`espn/standings`](../models/espn/standings.md) | 0.03 / call | sync | Get current standings/rankings for a league, organized by conference/division with full statistics. Season type '2'… |
| [`espn/team`](../models/espn/team.md) | ~0.01 | sync | Read a team's record, standing and next fixture by team_id. |
| [`espn/team-roster`](../models/espn/team-roster.md) | 0.03 / call | sync | Get full roster for a team including player profiles, injuries, and contract details. Each athlete includes… |
| [`espn/team-schedule`](../models/espn/team-schedule.md) | ~0.01 | sync | List a team's fixtures and results with event_ids for `event`. |
| [`espn/teams`](../models/espn/teams.md) | 0.03 / call | sync | Get all teams for a given league with IDs, names, logos, and links. Returns a complete roster of teams participating… |
| [`etimad/get-tender`](../models/etimad/get-tender.md) | ~0.01 | sync | After search_tenders, to read one tender's full public notice. |
| [`etimad/list-lookups`](../models/etimad/list-lookups.md) | ~0.01 | sync | To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects… |
| [`etimad/search-announcements`](../models/etimad/search-announcements.md) | ~0.01 | sync | To list direct-buy / limited-tender notices, which are not in search_tenders. |
| [`etimad/search-future-projects`](../models/etimad/search-future-projects.md) | ~0.01 | sync | To see procurement an agency plans to tender, before a tender is published. |
| [`etimad/search-prequalifications`](../models/etimad/search-prequalifications.md) | ~0.01 | sync | To list pre-qualification invitations (a separate surface from tenders and announcements). |
| [`etimad/search-tenders`](../models/etimad/search-tenders.md) | ~0.01 | sync | To find tenders by keyword/filters or to resolve a 12-digit reference number to its tender_id_string before calling… |
| [`etsy/category-listings`](../models/etsy/category-listings.md) | ~0.00107 | sync | List product listings from a specified Etsy category path. Returns item titles, URLs, current and original pricing,… |
| [`etsy/listing`](../models/etsy/listing.md) | ~0.01 | sync | You have a listing id or an etsy.com/listing/{id}/ URL. |
| [`etsy/listing-variations`](../models/etsy/listing-variations.md) | ~0.01 | sync | A listing shows has_variation_pricing or you need the option values a buyer can pick. |
| [`etsy/product`](../models/etsy/product.md) | ~0.00187 | sync | Look up one Etsy listing by id and get its price, images, description, rating, reviews count, shop, category,… |
| [`etsy/search`](../models/etsy/search.md) | ~0.0009 | sync | Search Etsy listings by keyword, the same results an Etsy search or /market page shows, with optional sort, price… |
| [`etsy/search-suggestions`](../models/etsy/search-suggestions.md) | ~0.01 | sync | Expand or normalize a shopping query before looking for listings elsewhere. |
| [`etsy/shop`](../models/etsy/shop.md) | ~0.0009 | sync | Look up one Etsy shop by name and get its id, location, sales, active listings, rating, reviews count, followers,… |
| [`etsy/shop-listings`](../models/etsy/shop-listings.md) | ~0.0009 | sync | List one Etsy shop's active listings by shop name, a page at a time, and get title, price, original price and image… |
| [`etsy/shop-reviews`](../models/etsy/shop-reviews.md) | ~0.00203 | sync | List customer reviews for an Etsy shop by shop name, sorted newest first. Each record includes the star rating, review… |
| [`etsy/shop-sections`](../models/etsy/shop-sections.md) | ~0.01 | sync | You have a shop_id from a listing and want the shop's catalog structure and active listing counts. |
| [`etsy/similar-listings`](../models/etsy/similar-listings.md) | ~0.01 | sync | Fan out from one known listing to related listings. |
| [`eur-lex/law-act`](../models/eur-lex/law-act.md) | ~0.01 | sync | Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g. |
| [`eur-lex/law-act-text`](../models/eur-lex/law-act-text.md) | ~0.01 | sync | Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the… |
| [`eur-lex/law-official-journal`](../models/eur-lex/law-official-journal.md) | ~0.01 | sync | Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series… |
| [`eur-lex/law-search`](../models/eur-lex/law-search.md) | ~0.01 | sync | Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body… |
| [`eur-lex/law-transposition`](../models/eur-lex/law-transposition.md) | ~0.01 | sync | National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number):… |
| [`eur-lex/tenders-tender`](../models/eur-lex/tenders-tender.md) | ~0.01 | sync | One TED procurement notice by publication number (e.g. |
| [`eur-lex/tenders-tenders`](../models/eur-lex/tenders-tenders.md) | ~0.01 | sync | Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code,… |
| [`europepmc/annotations`](../models/europepmc/annotations.md) | ~0.01 | sync | After `search` or `get`, to list the genes, diseases, chemicals, organisms or accessions an article discusses with… |
| [`europepmc/full-text`](../models/europepmc/full-text.md) | ~0.01 | sync | Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`. |
| [`europepmc/get`](../models/europepmc/get.md) | ~0.01 | sync | Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which… |
| [`europepmc/search`](../models/europepmc/search.md) | ~0.01 | sync | Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract… |
| [`eurostat/city-price-parities`](../models/eurostat/city-price-parities.md) | ~0.01 | sync | The 'how expensive is EU city X relative to Brussels' question at half-year granularity. |
| [`eurostat/get-dataset`](../models/eurostat/get-dataset.md) | ~0.01 | sync | After search_datasets, to learn which dimensions and codes a dataset accepts before calling query_data. |
| [`eurostat/goods-trade-by-product`](../models/eurostat/goods-trade-by-product.md) | ~0.01 | sync | Questions like 'EU imports of HS 8541 from China by month this year' or 'German exports of HS 870380 to the US since… |
| [`eurostat/industrial-production-by-product`](../models/eurostat/industrial-production-by-product.md) | ~0.01 | sync | Questions like 'EU production value of plastic packaging by country' or 'how many tonnes of polyethylene bags did… |
| [`eurostat/price-level-indices`](../models/eurostat/price-level-indices.md) | ~0.01 | sync | The 'how expensive is country X relative to the EU' question. |
| [`eurostat/query-data`](../models/eurostat/query-data.md) | ~0.01 | sync | Any dataset code from search_datasets once get_dataset has shown its dimensions and codes. |
| [`eurostat/search-datasets`](../models/eurostat/search-datasets.md) | ~0.01 | sync | Start here to find a dataset code (for example 'price level indices' -> prc_ppp_ind_1, tec00120) before calling… |
| [`eventbrite/search`](../models/eventbrite/search.md) | 0.01 / call | sync | Search Eventbrite events by keyword and location, with title, date, venue, price, organizer and event link. |
| [`exa/answer`](../models/exa/answer.md) | 0.0075 / call | sync | Returns direct answers and cited web sources for a given query. Supports custom retrieval modes, optional full page… |
| [`exa/contents`](../models/exa/contents.md) | 0.0045 / call | sync | Extract clean page contents for a list of URLs: full text, highlights, AI summaries and metadata, from cache or with a… |
| [`exa/search`](../models/exa/search.md) | 0.0105 / call | sync | Neural web search for AI apps and agents. Ask in natural language and get the most relevant pages, with optional… |
| [`expedia/car-rental`](../models/expedia/car-rental.md) | 0.002084–0.01042 | sync | Search car rental quotes, vehicle categories, and vendor rates on Expedia using location keywords or car search URLs. |
| [`expedia/profile`](../models/expedia/profile.md) | 0.002084 | sync | Retrieve comprehensive hotel information, star classifications, guest review scores, and physical location data from… |
| [`expedia/reviews`](../models/expedia/reviews.md) | 0.002084–0.02084 | sync | List guest reviews, ratings, and stay details for a specific property using an Expedia or Hotels.com hotel URL. |
| [`expedia/search`](../models/expedia/search.md) | 0.002084–0.018756 | sync | Search for hotels and accommodation listings on Expedia by destination keyword. Returns property details, nightly… |
| [`facebook/ad-details`](../models/facebook/ad-details.md) | ~0.0012 | sync | Look up a single Meta Ad Library ad by ID or URL and get the advertiser, creative text, call-to-action, platforms, and… |
| [`facebook/ad-details-full`](../models/facebook/ad-details-full.md) | ~0.00462 | sync | Pull one Meta Ad Library ad with its creative: every carousel variant, image and video URL, headline, body, and call… |
| [`facebook/ad-transcript`](../models/facebook/ad-transcript.md) | ~0.0012 | sync | Get the spoken-word transcript of a Meta Ad Library video ad by ad ID or URL. |
| [`facebook/ads-search`](../models/facebook/ads-search.md) | ~0.0011 | sync | Search the Meta Ad Library by keyword and get matching ads (advertiser, creative text, CTA, platforms, and run dates)… |
| [`facebook/company-ads`](../models/facebook/company-ads.md) | ~0.0011 | sync | List the Meta Ad Library ads a company is running by page ID or company name (creative text, format, platforms, and… |
| [`facebook/event-details`](../models/facebook/event-details.md) | ~0.0012 | sync | Fetch full details for a single Facebook event by ID or URL (name, schedule, venue, hosts, and attendance) as… |
| [`facebook/events`](../models/facebook/events.md) | ~0.0012 | sync | List public Facebook events for a city or place by its events-page URL (event name, date, venue, and attendance) as… |
| [`facebook/events-search`](../models/facebook/events-search.md) | ~0.0012 | sync | Search public Facebook events by keyword and get structured event records (name, schedule, venue, pricing, and… |
| [`facebook/followers`](../models/facebook/followers.md) | ~0.12 | sync | List the public followers (or accounts followed) of any Facebook page or profile URL as normalized JSON records. |
| [`facebook/group-posts`](../models/facebook/group-posts.md) | ~0.0012 | sync | Fetch recent posts from any public Facebook group by URL: text, author, reactions, and comment counts. |
| [`facebook/marketplace`](../models/facebook/marketplace.md) | ~0.0012 | sync | Search Facebook Marketplace listings by keyword near a location, filter by price, condition, delivery, recency, and… |
| [`facebook/marketplace-item`](../models/facebook/marketplace-item.md) | ~0.0012 | sync | Fetch full details for a single Facebook Marketplace listing by ID or URL (title, price, location, photos, and… |
| [`facebook/marketplace-location-search`](../models/facebook/marketplace-location-search.md) | ~0.0012 | sync | Resolve a place name to Facebook Marketplace locations with coordinates and metadata as normalized JSON. |
| [`facebook/page-contact`](../models/facebook/page-contact.md) | ~0.0012 | sync | Look up a Facebook Page's public contact details (email, phone, website, and address) by page URL or ID. |
| [`facebook/page-lookup`](../models/facebook/page-lookup.md) | ~0.00975 | sync | Look up Facebook Pages and profiles by name with Facebook's own quick search. A name lookup that returns basic… |
| [`facebook/photos`](../models/facebook/photos.md) | ~0.0012 | sync | Fetch recent photos posted by any public Facebook page or profile (image URLs, captions, and dimensions) as normalized… |
| [`facebook/post`](../models/facebook/post.md) | ~0.0012 | sync | Fetch a single Facebook post by URL with its text and engagement counts (likes, comments, shares, views). |

Page 8 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-7.md) · [Next page](api-9.md)
