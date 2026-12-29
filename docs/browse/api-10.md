# SandBase data APIs · `espn/teams` to `financial-datasets/insider-trades`

Page 10 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-9.md) · [Next page](api-11.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call (1845 of 4384)](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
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
| [`etsy/reviews`](../models/etsy/reviews.md) | examples: 0.002084–0.01042 | sync | List customer feedback and ratings for a specific Etsy storefront using its shop name or URL. |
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
| [`eventbrite/city-events`](../models/eventbrite/city-events.md) | example: 0.002459 | sync | List public events in an Eventbrite city by location slug, with optional filtering by category and search keyword. |
| [`eventbrite/city-featured-events`](../models/eventbrite/city-featured-events.md) | example: 0.002459 | sync | List featured events from specific city page sections on Eventbrite, including top, nearby, free, or nightlife listings. |
| [`eventbrite/city-venues`](../models/eventbrite/city-venues.md) | example: 0.045 | sync | List venues hosting events in a specified city, including addresses, geographic coordinates, and associated event… |
| [`eventbrite/event-categories`](../models/eventbrite/event-categories.md) | example: 0.0045 | sync | List the predefined event categories used by Eventbrite, including their internal slugs, display names, and rankings. |
| [`eventbrite/event-detail`](../models/eventbrite/event-detail.md) | example: 0.001 | sync | Look up full details for an individual Eventbrite event using its event ID or URL. Returns venue location, dates and… |
| [`eventbrite/events-by-date`](../models/eventbrite/events-by-date.md) | example: 0.002459 | sync | List Eventbrite events happening within relative timeframes such as today, this weekend, or this month. Filter… |
| [`eventbrite/free-events`](../models/eventbrite/free-events.md) | example: 0.002459 | sync | List free events on Eventbrite by location, category, and keyword. Returns event schedules, venue names, street… |
| [`eventbrite/free-events-by-date`](../models/eventbrite/free-events-by-date.md) | example: 0.002459 | sync | List free Eventbrite events filtered by date range, location, category, or keyword. Returns venue addresses,… |
| [`eventbrite/nearby-cities`](../models/eventbrite/nearby-cities.md) | example: 0.0045 | sync | List neighboring cities with active Eventbrite events based on a specified city location slug. |
| [`eventbrite/online-events`](../models/eventbrite/online-events.md) | example: 0.002459 | sync | List public virtual events on Eventbrite with options to filter by category and search keywords. |
| [`eventbrite/organizer-collections`](../models/eventbrite/organizer-collections.md) | example: 0.002459 | sync | List public event collections curated by an Eventbrite organizer using their organizer ID or profile URL. |
| [`eventbrite/organizer-detail`](../models/eventbrite/organizer-detail.md) | example: 0.002876 | sync | Get profile information, audience metrics, and event counts for an Eventbrite organizer using their organizer ID or… |
| [`eventbrite/organizer-events`](../models/eventbrite/organizer-events.md) | example: 0.002459 | sync | List events hosted by an Eventbrite organizer using their profile ID or URL. |
| [`eventbrite/popular-cities`](../models/eventbrite/popular-cities.md) | example: 0.0045 | sync | List featured Eventbrite cities along with their location slugs and rankings. Accepts an optional limit parameter to… |
| [`eventbrite/search`](../models/eventbrite/search.md) | 0.01 / call | sync | Search Eventbrite events by keyword and location, with title, date, venue, price, organizer and event link. |
| [`eventbrite/top-organizers`](../models/eventbrite/top-organizers.md) | example: 0.023041 | sync | List popular event organizers and their follower counts for a specified city. Provide a formatted city slug to… |
| [`eventbrite/trending-searches`](../models/eventbrite/trending-searches.md) | example: 0.0045 | sync | List popular search queries and ranking scores for a specific city on Eventbrite using a localized city slug. |
| [`exa/answer`](../models/exa/answer.md) | 0.0075 / call | sync | Returns direct answers and cited web sources for a given query. Supports custom retrieval modes, optional full page… |
| [`exa/contents`](../models/exa/contents.md) | 0.0045 / call | sync | Extract clean page contents for a list of URLs: full text, highlights, AI summaries and metadata, from cache or with a… |
| [`exa/search`](../models/exa/search.md) | 0.0105 / call | sync | Neural web search for AI apps and agents. Ask in natural language and get the most relevant pages, with optional… |
| [`expedia/car-rental`](../models/expedia/car-rental.md) | examples: 0.002084–0.01042 | sync | Search car rental quotes, vehicle categories, and vendor rates on Expedia using location keywords or car search URLs. |
| [`expedia/profile`](../models/expedia/profile.md) | example: 0.002084 | sync | Retrieve comprehensive hotel information, star classifications, guest review scores, and physical location data from… |
| [`expedia/reviews`](../models/expedia/reviews.md) | examples: 0.002084–0.02084 | sync | List guest reviews, ratings, and stay details for a specific property using an Expedia or Hotels.com hotel URL. |
| [`expedia/search`](../models/expedia/search.md) | examples: 0.002084–0.018756 | sync | Search for hotels and accommodation listings on Expedia by destination keyword. Returns property details, nightly… |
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
| [`facebook/post-comments`](../models/facebook/post-comments.md) | 0.028571 / call | sync | Get comments for a Facebook post ID with cursor pagination. Use it to review discussion associated with a known public… |
| [`facebook/post-transcript`](../models/facebook/post-transcript.md) | ~0.0012 | sync | Get the spoken-word transcript of any public Facebook video post by URL as normalized JSON. |
| [`facebook/posts-batch`](../models/facebook/posts-batch.md) | example: 0.002084 | sync | Retrieve content, author details, and engagement metrics for multiple Facebook posts using an array of post links. |
| [`facebook/profile`](../models/facebook/profile.md) | ~0.0012 | sync | Fetch a Facebook page's public profile (likes, followers, category, about) by URL or handle. |
| [`facebook/profile-events`](../models/facebook/profile-events.md) | ~0.0012 | sync | List upcoming and past events hosted by any public Facebook page by URL (name, schedule, venue, and host) as… |
| [`facebook/profile-id`](../models/facebook/profile-id.md) | 0.028571 / call | sync | Resolve the numeric Facebook profile ID behind a profile path such as "zuck", for use with endpoints that need a… |
| [`facebook/profile-posts`](../models/facebook/profile-posts.md) | 0.028571 / call | sync | Get public posts for a Facebook profile ID with cursor pagination. Use it to browse a known profile's public posting… |
| [`facebook/profile-reels`](../models/facebook/profile-reels.md) | ~0.0012 | sync | List a Facebook page's reels by URL with cursor pagination (caption, view count, permalink, thumbnail). |
| [`facebook/search-companies`](../models/facebook/search-companies.md) | ~0.0011 | sync | Search the Meta Ad Library for advertisers by keyword and get matching pages: page ID, category, verification,… |
| [`facebook/search-pages`](../models/facebook/search-pages.md) | ~0.123 | sync | Search Facebook Pages by keyword, optionally narrowed to a location, and get structured page profiles (name, category,… |
| [`facebook/search-post`](../models/facebook/search-post.md) | 0.028571 / call | sync | Search public Facebook posts by keyword with optional inclusive date-range filters and cursor pagination. Use it to… |
| [`facebook/search-posts`](../models/facebook/search-posts.md) | ~0.03 | sync | Search public Facebook posts by keyword, optionally filtered by location, and get structured post records (text,… |
| [`fanqie/book-detail`](../models/fanqie/book-detail.md) | example: 0.025001 | sync | Get detailed metadata for a Fanqie Novel book using its book identifier or page link. Returns author information,… |
| [`fanqie/categories`](../models/fanqie/categories.md) | example: 0.0045 | sync | List ranking categories on Fanqie Novel along with their category identifiers and target reader demographics. Accepts… |
| [`fanqie/ranking`](../models/fanqie/ranking.md) | example: 0.045 | sync | List top-ranked novels across Fanqie categories, segmented by reader audience and chart type. |
| [`fca-register/get-firm`](../models/fca-register/get-firm.md) | ~0.01 | sync | You have a firm_id or FRN (from search_firms, a controlled function or a register URL) and need the full regulatory… |
| [`fca-register/get-fund`](../models/fca-register/get-fund.md) | ~0.01 | sync | You have a fund_id (from search_funds, a sub-fund list or a register URL) and need the full record. |
| [`fca-register/get-individual`](../models/fca-register/get-individual.md) | ~0.01 | sync | You have an individual_id (from search_individuals, a firm's individuals or a register URL) and need the full record. |
| [`fca-register/list-downloads`](../models/fca-register/list-downloads.md) | ~0.01 | sync | You want a whole register extract (investment firms, PSD/EMD agents, appointed representatives ...) rather than… |
| [`fca-register/list-register`](../models/fca-register/list-register.md) | ~0.01 | sync | You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns… |
| [`fca-register/search-firms`](../models/fca-register/search-firms.md) | ~0.01 | sync | You know (part of) a firm's name or its FRN and need its status, sectors, permission categories or the `firm_id` that… |
| [`fca-register/search-funds`](../models/fca-register/search-funds.md) | ~0.01 | sync | You know (part of) a fund or umbrella name or a PRN and need its status, structure or the `fund_id` that get_fund takes. |
| [`fca-register/search-individuals`](../models/fca-register/search-individuals.md) | ~0.01 | sync | You know an individual's name (or IRN) and need their status, roles, the firms they are approved at or the… |
| [`fda/adverse-events-device-events`](../models/fda/adverse-events-device-events.md) | ~0.01 | sync | Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a… |
| [`fda/approvals-first-generics`](../models/fda/approvals-first-generics.md) | ~0.01 | sync | Loss of exclusivity in practice: when the first generic of a brand was approved and by whom. |
| [`fda/approvals-novel-drug-approvals`](../models/fda/approvals-novel-drug-approvals.md) | ~0.01 | sync | Launch tracking: which new drugs FDA approved this year or in a past year (2021 on), or when a given new drug was… |
| [`fda/biologics-cell-gene-therapies`](../models/fda/biologics-cell-gene-therapies.md) | ~0.01 | sync | Which cell and gene therapies FDA has approved, when, by whom, and when their exclusivities end. |
| [`fda/biologics-purple-book`](../models/fda/biologics-purple-book.md) | ~0.01 | sync | Biologic loss of exclusivity: when a reference product's 12-year exclusivity ends, which biosimilars and… |
| [`fda/devices-device-classifications`](../models/fda/devices-device-classifications.md) | ~0.01 | sync | What a product code means and how it is regulated, which product codes a regulation covers, or the class III codes for… |
| [`fda/devices-device-udi`](../models/fda/devices-device-udi.md) | ~0.01 | sync | Identify a device from a UDI barcode or DI, list a brand's or company's GUDID versions and models, or link a marketed… |
| [`fda/devices-pma-approvals`](../models/fda/devices-pma-approvals.md) | ~0.01 | sync | Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or… |
| [`fda/patent-challenges-paragraph-iv-certifications`](../models/fda/patent-challenges-paragraph-iv-certifications.md) | ~0.01 | sync | Small-molecule loss of exclusivity: whether generic makers have challenged a brand's patents and when, whether 180-day… |
| [`fda/recall-stats`](../models/fda/recall-stats.md) | example: 0.027583 | sync | Retrieve aggregated recall totals for drugs and food products grouped by risk classification, firm name, or release… |
| [`fda/records-complete-response-letter`](../models/fda/records-complete-response-letter.md) | ~0.01 | sync | Read the deficiencies FDA cited and the steps it asked for in a CRL, after complete_response_letters or straight from… |
| [`fda/records-complete-response-letters`](../models/fda/records-complete-response-letters.md) | ~0.01 | sync | Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or… |
| [`fda/records-device-clearances`](../models/fda/records-device-clearances.md) | ~0.01 | sync | Search device 510(k) submission decision records and resolve a k_number. |
| [`fda/records-device-recalls`](../models/fda/records-device-recalls.md) | ~0.01 | sync | Search medical device enforcement recall records and resolve a recall_number. |
| [`fda/records-drug-application-documents`](../models/fda/records-drug-application-documents.md) | ~0.01 | sync | Find an application's approval letters, labels or FDA reviews and their dates, e.g. |
| [`fda/records-drug-applications`](../models/fda/records-drug-applications.md) | ~0.01 | sync | Search Drugs@FDA applications and submission histories, or resolve an application_number. |
| [`fda/records-drug-events`](../models/fda/records-drug-events.md) | ~0.01 | sync | FAERS drug adverse event reports: patient reactions, suspect and concomitant drugs, seriousness and reporter… |
| [`fda/records-drug-labels`](../models/fda/records-drug-labels.md) | ~0.01 | sync | Search structured drug labeling and resolve a source label id. |
| [`fda/records-drug-ndc`](../models/fda/records-drug-ndc.md) | ~0.01 | sync | NDC Directory product listings: product NDC, brand and generic names, labeler, dosage form, route, active ingredients,… |
| [`fda/records-drug-recalls`](../models/fda/records-drug-recalls.md) | ~0.01 | sync | Search drug enforcement recall records, including classification, reason and recall status. |
| [`fda/records-drug-shortages`](../models/fda/records-drug-shortages.md) | ~0.01 | sync | FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued),… |
| [`fda/records-food-recalls`](../models/fda/records-food-recalls.md) | ~0.01 | sync | Search food enforcement recall records and resolve a recall_number. |
| [`fda/records-orange-book`](../models/fda/records-orange-book.md) | ~0.01 | sync | Check generic equivalence ratings, patent expiries, patent use codes and exclusivities for a drug, e.g. |
| [`fda/records-orphan-designation`](../models/fda/records-orphan-designation.md) | ~0.01 | sync | Get a clean record for a pasted OOPD page (detailedIndex.cfm?cfgridkey=...) or re-read a designation found with… |
| [`fda/records-orphan-designations`](../models/fda/records-orphan-designations.md) | ~0.01 | sync | Find orphan designations for a disease or drug, a sponsor's orphan programs, orphan approvals in a time window, or… |
| [`fda/records-warning-letter`](../models/fda/records-warning-letter.md) | ~0.01 | sync | Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a… |
| [`fda/records-warning-letters`](../models/fda/records-warning-letters.md) | ~0.01 | sync | Find warning letters about a company, product, ingredient or violation type, or recent letters from one FDA center. |
| [`fda/substances-substances`](../models/fda/substances-substances.md) | ~0.01 | sync | Resolve an ingredient to its UNII or a UNII to its names, map between CAS, ATC, MeSH and RxNorm codes, or find a… |
| [`fec/candidates`](../models/fec/candidates.md) | ~0.01 | sync | Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or… |
| [`fec/committee-totals`](../models/fec/committee-totals.md) | ~0.01 | sync | How much a campaign, PAC or party committee raised, spent and has on hand in a cycle. |
| [`fec/committees`](../models/fec/committees.md) | ~0.01 | sync | Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate. |
| [`fec/disbursements`](../models/fec/disbursements.md) | ~0.01 | sync | See what a campaign, PAC or party committee spent money on, or which committees paid a vendor or another committee. |
| [`fec/filings`](../models/fec/filings.md) | ~0.01 | sync | List a committee's or candidate's FEC filings, find the latest quarterly report, or get links to the filed documents. |
| [`fec/independent-expenditures`](../models/fec/independent-expenditures.md) | ~0.01 | sync | Who spent independently for or against a candidate and how much, or what a super PAC spent on which races. |
| [`fec/receipt-aggregates`](../models/fec/receipt-aggregates.md) | ~0.01 | sync | Where a committee's individual money comes from: small versus large donors, top states or top employers. |
| [`financial-datasets/analyst-estimates`](../models/financial-datasets/analyst-estimates.md) | 0.02 / call | sync | Get Analyst Estimates from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/company-facts`](../models/financial-datasets/company-facts.md) | 0.02 / call | sync | Get Company Facts from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/earnings`](../models/financial-datasets/earnings.md) | 0.02 / call | sync | Get the most recent earnings snapshot for a ticker. Optional change fields are returned only when available. |
| [`financial-datasets/filings`](../models/financial-datasets/filings.md) | 0.02 / call | sync | Get Company SEC Filings from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/filings-items`](../models/financial-datasets/filings-items.md) | 0.02 / call | sync | Get SEC Filing Items from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/financial-metrics`](../models/financial-datasets/financial-metrics.md) | 0.02 / call | sync | Get financial metrics for a ticker, including valuation, profitability, efficiency, liquidity, leverage, growth, and… |
| [`financial-datasets/financial-metrics-snapshot`](../models/financial-datasets/financial-metrics-snapshot.md) | 0.02 / call | sync | Get the real-time financial metrics snapshot for a stock, including valuation ratios, profitability, efficiency,… |
| [`financial-datasets/financials`](../models/financial-datasets/financials.md) | 0.02 / call | sync | Get Financial Statements from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/financials-balance-sheets`](../models/financial-datasets/financials-balance-sheets.md) | 0.02 / call | sync | Get Balance Sheets from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/financials-cash-flow-statements`](../models/financial-datasets/financials-cash-flow-statements.md) | 0.02 / call | sync | Get Cash Flow Statements from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/financials-income-statements`](../models/financial-datasets/financials-income-statements.md) | 0.02 / call | sync | Get Income Statements from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/financials-search-screener`](../models/financial-datasets/financials-search-screener.md) | 0.02 / call | sync | Screen US public companies by financial metrics such as revenue, net income or P/E, with gt/lt/eq filters and ticker… |
| [`financial-datasets/index-funds`](../models/financial-datasets/index-funds.md) | 0.02 / call | sync | Holdings of an ETF or index fund by ticker, with fund name, asset class, net assets and each holding's weight. |
| [`financial-datasets/insider-trades`](../models/financial-datasets/insider-trades.md) | 0.02 / call | sync | Get insider trades like buys and sells for a ticker by a company insider. |

Page 10 of 30 · [All api ranges](../INDEX.md#api) · [Previous page](api-9.md) · [Next page](api-11.md)
