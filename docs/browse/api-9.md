# SandBase data APIs · `facebook/post-comments` to `flickr/related-tags`

Page 9 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-8.md) · [Next page](api-10.md)

[Search all data APIs](https://sandbaseai.github.io/cli/catalog/#filters=type=api) · [Compare USD per call](https://sandbaseai.github.io/cli/catalog/#filters=type=api&sort=call) · [Check free API quota](https://sandbaseai.github.io/cli/api-quota/) · [查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)

Snapshot prices in USD. ~ marks a reference price. [Check current pricing](https://sandbaseai.github.io/cli/#inspect) before running a request.

[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)

| name | price (USD) | modes | description |
|---|---|---|---|
| [`facebook/post-comments`](../models/facebook/post-comments.md) | 0.028571 / call | sync | Get comments for a Facebook post ID with cursor pagination. Use it to review discussion associated with a known public… |
| [`facebook/post-transcript`](../models/facebook/post-transcript.md) | ~0.0012 | sync | Get the spoken-word transcript of any public Facebook video post by URL as normalized JSON. |
| [`facebook/profile`](../models/facebook/profile.md) | ~0.0012 | sync | Fetch a Facebook page's public profile (likes, followers, category, about) by URL or handle. |
| [`facebook/profile-events`](../models/facebook/profile-events.md) | ~0.0012 | sync | List upcoming and past events hosted by any public Facebook page by URL (name, schedule, venue, and host) as… |
| [`facebook/profile-id`](../models/facebook/profile-id.md) | 0.028571 / call | sync | Resolve the numeric Facebook profile ID behind a profile path such as "zuck", for use with endpoints that need a… |
| [`facebook/profile-posts`](../models/facebook/profile-posts.md) | 0.028571 / call | sync | Get public posts for a Facebook profile ID with cursor pagination. Use it to browse a known profile's public posting… |
| [`facebook/profile-reels`](../models/facebook/profile-reels.md) | ~0.0012 | sync | List a Facebook page's reels by URL with cursor pagination (caption, view count, permalink, thumbnail). |
| [`facebook/search-companies`](../models/facebook/search-companies.md) | ~0.0011 | sync | Search the Meta Ad Library for advertisers by keyword and get matching pages: page ID, category, verification,… |
| [`facebook/search-pages`](../models/facebook/search-pages.md) | ~0.123 | sync | Search Facebook Pages by keyword, optionally narrowed to a location, and get structured page profiles (name, category,… |
| [`facebook/search-post`](../models/facebook/search-post.md) | 0.028571 / call | sync | Search public Facebook posts by keyword with optional inclusive date-range filters and cursor pagination. Use it to… |
| [`facebook/search-posts`](../models/facebook/search-posts.md) | ~0.03 | sync | Search public Facebook posts by keyword, optionally filtered by location, and get structured post records (text,… |
| [`fanqie/book-detail`](../models/fanqie/book-detail.md) | 0.025001 | sync | Get detailed metadata for a Fanqie Novel book using its book identifier or page link. Returns author information,… |
| [`fanqie/categories`](../models/fanqie/categories.md) | 0.0045 | sync | List ranking categories on Fanqie Novel along with their category identifiers and target reader demographics. Accepts… |
| [`fanqie/ranking`](../models/fanqie/ranking.md) | 0.045 | sync | List top-ranked novels across Fanqie categories, segmented by reader audience and chart type. |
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
| [`financial-datasets/institutional-holdings`](../models/financial-datasets/institutional-holdings.md) | 0.02 / call | sync | 13F institutional holdings of a US stock by ticker: holder, shares, value and report period. |
| [`financial-datasets/ipos`](../models/financial-datasets/ipos.md) | 0.16 / call | sync | Recent US IPO and registration filings (S-1, F-1 and amendments) with company, form type and filing links. |
| [`financial-datasets/kpi-guidance`](../models/financial-datasets/kpi-guidance.md) | 0.02 / call | sync | Get structured forward guidance from earnings releases. Returns ranges, point estimates, and directional signals. |
| [`financial-datasets/kpi-metrics`](../models/financial-datasets/kpi-metrics.md) | 0.02 / call | sync | Get sector-specific operational KPIs for a ticker. Includes metrics like load factor, CET1 ratio, same-store sales,… |
| [`financial-datasets/kpi-non-gaap`](../models/financial-datasets/kpi-non-gaap.md) | 0.02 / call | sync | Get non-GAAP financial metrics with GAAP equivalents and key adjustments. |
| [`financial-datasets/macro-interest-rates`](../models/financial-datasets/macro-interest-rates.md) | 0.02 / call | sync | The daily policy rate of one central bank: one row per calendar day, newest first, 10 rows per page. A rate change… |
| [`financial-datasets/macro-interest-rates-snapshot`](../models/financial-datasets/macro-interest-rates-snapshot.md) | 0.02 / call | sync | The newest published policy rate of every central bank we cover, one row per bank with the date it is in effect. Pass… |
| [`financial-datasets/news`](../models/financial-datasets/news.md) | 0.02 / call | sync | Get recent news articles for a specific company or the broad market. Pass a ticker for company-specific news, or omit… |
| [`financial-datasets/prices`](../models/financial-datasets/prices.md) | 0.02 / call | sync | Get Historical Stock Prices from Financial Datasets. Returns the official Financial Datasets API response unchanged. |
| [`financial-datasets/prices-snapshot`](../models/financial-datasets/prices-snapshot.md) | 0.02 / call | sync | Get the real-time price snapshot for a stock, including the current price, day change, and day change percent. |
| [`finviz/insider-trading`](../models/finviz/insider-trading.md) | 0.01 / call | async | List recent insider transactions in US stocks from Finviz with insider, relationship, transaction type, shares, price… |
| [`finviz/market-movers`](../models/finviz/market-movers.md) | 0.01 / call | async | List today's US stock market movers on Finviz such as top gainers, top losers, new highs and unusual volume, with… |
| [`finviz/news-sentiment`](../models/finviz/news-sentiment.md) | 0.01 / call | async | Get recent news headlines for a US ticker from Finviz with source, time and a sentiment score for each headline. |
| [`finviz/screener`](../models/finviz/screener.md) | 0.01 / call | async | Screen US stocks on Finviz with filter codes for valuation, performance, technicals and fundamentals, returning… |
| [`finviz/ticker-sectors`](../models/finviz/ticker-sectors.md) | 0.01 / call | async | Get the sector, industry and multi-period performance of a list of US tickers from Finviz. |
| [`firecrawl/batch/scrape`](../models/firecrawl/batch/scrape.md) | 0.0075 | async | Scrape multiple URLs in a single batch job. Submit a list of URLs and poll for results as each page completes. |
| [`firecrawl/crawl`](../models/firecrawl/crawl.md) | 0.0075 | async | Crawl an entire website starting from a URL. Discovers and scrapes all reachable pages, returning clean markdown for… |
| [`firecrawl/government-search`](../models/firecrawl/government-search.md) | ~0.001 | sync | Use first for any US government, legal, tax, court, permit, statute, regulation, grant or procurement question, before… |
| [`firecrawl/map`](../models/firecrawl/map.md) | 0.0075 / call | sync | Discovers and returns URLs found across a target website. Provide an HTTPS target address and define the maximum link… |
| [`firecrawl/maps-directions`](../models/firecrawl/maps-directions.md) | ~0.01 | sync | Routes between two addresses, place names, or coordinate pairs. |
| [`firecrawl/maps-rating-trend`](../models/firecrawl/maps-rating-trend.md) | ~0.01 | sync | Monthly rating trend for one business from its newest 60 reviews (one request): per calendar month the review count,… |
| [`firecrawl/maps-reviews`](../models/firecrawl/maps-reviews.md) | ~0.02 | sync | Public reviews (e.g. |
| [`firecrawl/maps-search`](../models/firecrawl/maps-search.md) | ~0.02 | sync | Find businesses such as restaurants, cafes, hotels and shops on Maps by free-text query (name and/or 'category in… |
| [`firecrawl/research-inspect`](../models/firecrawl/research-inspect.md) | ~0.001 | sync | Read a paper's metadata and abstract without retrieving full text. |
| [`firecrawl/research-read`](../models/firecrawl/research-read.md) | ~0.001 | sync | Retrieve paper passages relevant to a question. |
| [`firecrawl/research-related`](../models/firecrawl/research-related.md) | ~0.001 | sync | Find similar work, papers citing a seed or its references, ranked for your research question. |
| [`firecrawl/research-search`](../models/firecrawl/research-search.md) | ~0.001 | sync | Find research papers, studies and preprints about a topic or research question, for a literature review or to cite the… |
| [`firecrawl/scrape`](../models/firecrawl/scrape.md) | 0.0075 / call | sync | Scrapes content from target web pages with automatic handling of JavaScript rendering. Returns extracted page data… |
| [`firecrawl/search`](../models/firecrawl/search.md) | 0.015 / call | sync | Searches the web using a text query and returns relevant pages with their titles, descriptions, and source URLs.… |
| [`firecrawl/trends-interest-by-region`](../models/firecrawl/trends-interest-by-region.md) | ~0.01 | sync | Where a term is most popular: top states, countries, metros or cities. |
| [`firecrawl/trends-interest-over-time`](../models/firecrawl/trends-interest-over-time.md) | ~0.01 | sync | Trend lines, seasonality, or comparing popularity of terms over a period. |
| [`firecrawl/trends-related-queries`](../models/firecrawl/trends-related-queries.md) | ~0.01 | sync | Keyword research: what else people search alongside a term, and what is newly rising. |
| [`firecrawl/trends-suggestions`](../models/firecrawl/trends-suggestions.md) | ~0.001 | sync | Disambiguate a term (Apple the company vs the fruit) before comparing interest. |
| [`firecrawl/trends-trending-now`](../models/firecrawl/trends-trending-now.md) | ~0.01 | sync | What people are searching for right now in a country; news and breakout topics. |
| [`fireround/companies-profile`](../models/fireround/companies-profile.md) | ~0.01 | sync | One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its… |
| [`fireround/companies-rounds`](../models/fireround/companies-rounds.md) | ~0.01 | sync | Every funding round Fireround holds for one recently funded startup, as full round records, newest first: each with… |
| [`fireround/companies-search`](../models/fireround/companies-search.md) | ~0.01 | sync | Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country),… |
| [`fireround/investors-profile`](../models/fireround/investors-profile.md) | ~0.01 | sync | One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the… |
| [`fireround/investors-search`](../models/fireround/investors-search.md) | ~0.01 | sync | Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm… |
| [`fireround/investors-top`](../models/fireround/investors-top.md) | ~0.01 | sync | Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one… |
| [`fireround/news-latest`](../models/fireround/news-latest.md) | ~0.01 | sync | The latest startup funding news: articles from press and newswires about the rounds Fireround tracks, newest first,… |
| [`fireround/rounds-search`](../models/fireround/rounds-search.md) | ~0.01 | sync | Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or… |
| [`fireround/rounds-trending`](../models/fireround/rounds-trending.md) | ~0.01 | sync | The funding rounds first seen in the last three days that are being discussed most, ranked by distinct people posting… |
| [`fiscal-ai/company-list`](../models/fiscal-ai/company-list.md) | ~0.001 | sync | Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker. |
| [`fiscal-ai/company-profile`](../models/fiscal-ai/company-profile.md) | ~0.06 | sync | Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the… |
| [`fiscal-ai/company-segments-and-kpis`](../models/fiscal-ai/company-segments-and-kpis.md) | ~0.06 | sync | Call for the numbers a business is actually run on - segment revenue, units, subscribers - which never reach the three… |
| [`fiscal-ai/company-shares-outstanding`](../models/fiscal-ai/company-shares-outstanding.md) | ~0.06 | sync | Call when a per-share figure has to be computed, or when a dual-class structure means the headline share count is… |
| [`fiscal-ai/events-calendar`](../models/fiscal-ai/events-calendar.md) | ~0.03 | sync | Call to answer who reports when. |
| [`fiscal-ai/events-ir-events`](../models/fiscal-ai/events-ir-events.md) | ~0.06 | sync | Call to find what exists for a quarter before asking for any of it - the deck, the release, the report, the transcript. |
| [`fiscal-ai/events-transcript`](../models/fiscal-ai/events-transcript.md) | ~0.06 | sync | Call for what was said on the call, attributed and timed. |
| [`fiscal-ai/filings-list`](../models/fiscal-ai/filings-list.md) | ~0.03 | sync | Call to find out what exists and when it was filed, and to get the document links. |
| [`fiscal-ai/financials-adjusted-metrics`](../models/fiscal-ai/financials-adjusted-metrics.md) | ~0.06 | sync | Call when comparing against analyst estimates or consensus, which are quoted on an adjusted basis rather than a GAAP… |
| [`fiscal-ai/financials-balance-sheet`](../models/fiscal-ai/financials-balance-sheet.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-balance-sheet-as-reported`](../models/fiscal-ai/financials-balance-sheet-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/financials-cash-flow-statement`](../models/fiscal-ai/financials-cash-flow-statement.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-cash-flow-statement-as-reported`](../models/fiscal-ai/financials-cash-flow-statement-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/financials-income-statement`](../models/fiscal-ai/financials-income-statement.md) | ~0.002 | sync | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. |
| [`fiscal-ai/financials-income-statement-as-reported`](../models/fiscal-ai/financials-income-statement-as-reported.md) | ~0.06 | sync | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so… |
| [`fiscal-ai/fund-letters-companies`](../models/fiscal-ai/fund-letters-companies.md) | ~0.03 | sync | Call to find which companies professional investors are actually writing about, and how heavily, before asking what… |
| [`fiscal-ai/fund-letters-company`](../models/fiscal-ai/fund-letters-company.md) | ~0.03 | sync | Call for the qualitative case on a company as professional investors put it, with the stance and conviction attached. |
| [`fiscal-ai/fund-letters-investors`](../models/fiscal-ai/fund-letters-investors.md) | ~0.03 | sync | Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters. |
| [`fiscal-ai/fund-letters-list`](../models/fiscal-ai/fund-letters-list.md) | ~0.03 | sync | Call to see what was published in a quarter. |
| [`fiscal-ai/metrics-ratios-list`](../models/fiscal-ai/metrics-ratios-list.md) | ~0.001 | sync | Call to find a ratio id before requesting a series, and to check `hasDailyData` before asking for a daily one - not… |
| [`fiscal-ai/metrics-standardized`](../models/fiscal-ai/metrics-standardized.md) | ~0.001 | sync | Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name. |
| [`fiscal-ai/metrics-standardized-by-template`](../models/fiscal-ai/metrics-standardized-by-template.md) | ~0.001 | sync | Call rather than the full list when the template is already known - it is the only place the prose definition and the… |
| [`fiscal-ai/ownership-holders-list`](../models/fiscal-ai/ownership-holders-list.md) | ~0.001 | sync | Call to resolve an institution's name to the holder id that ownership/holder-holdings needs. |
| [`fiscal-ai/ownership-insider-holders`](../models/fiscal-ai/ownership-insider-holders.md) | ~0.03 | sync | Call for the current standing position of officers and directors, including holdings held through trusts and other… |
| [`fiscal-ai/ownership-insider-transactions`](../models/fiscal-ai/ownership-insider-transactions.md) | ~0.03 | sync | Call to see insider activity over time. |
| [`fiscal-ai/ownership-institutional-holders`](../models/fiscal-ai/ownership-institutional-holders.md) | ~0.03 | sync | Call to see who institutionally owns a company and who moved last quarter. |
| [`fiscal-ai/prices-daily`](../models/fiscal-ai/prices-daily.md) | ~0.002 | sync | Call for a daily close series. |
| [`fiscal-ai/prices-intraday`](../models/fiscal-ai/prices-intraday.md) | ~0.03 | sync | Call when the question is about movement within a session - a reaction to an announcement, say. |
| [`fiscal-ai/prices-splits`](../models/fiscal-ai/prices-splits.md) | ~0.03 | sync | Call to explain a discontinuity, or to reconcile against a price series from elsewhere that is not split-adjusted. |
| [`fiscal-ai/ratios-series`](../models/fiscal-ai/ratios-series.md) | ~0.03 | sync | Call for valuation, margin and leverage ratios already computed against the reported statements, rather than… |
| [`fiverr/search`](../models/fiverr/search.md) | ~0.036 | sync | Retrieve Fiverr gig listings from search or category URLs. Returns gig details including titles, pricing, delivery… |
| [`flickr/contact-photos`](../models/flickr/contact-photos.md) | 0.013416 | sync | Get recent photos uploaded by accounts that a target Flickr user follows using their NSID. Results return image URLs,… |
| [`flickr/group-discussions`](../models/flickr/group-discussions.md) | 0.024 | sync | List recent discussion posts from a specified Flickr group using its group NSID. |
| [`flickr/group-photos`](../models/flickr/group-photos.md) | 0.014395 | sync | Get the newest photos added to a Flickr group pool using the group's NSID. |
| [`flickr/multi-user-posts`](../models/flickr/multi-user-posts.md) | 0.013416 | sync | List recent photos from up to ten Flickr photographers in a single query. Filter results across the specified user IDs… |
| [`flickr/photo-detail`](../models/flickr/photo-detail.md) | 0.001 | sync | Get metadata, dimensions, direct image links, and license information for a single Flickr photo using its web URL or… |
| [`flickr/related-tags`](../models/flickr/related-tags.md) | 0.013416 | sync | List the most frequent co-occurring tags for a given Flickr tag based on the newest public photo uploads. Returns… |

Page 9 of 25 · [All api ranges](../INDEX.md#api) · [Previous page](api-8.md) · [Next page](api-10.md)
