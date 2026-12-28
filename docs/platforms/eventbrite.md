# Eventbrite API: 17 endpoints with pricing and code examples

Call 17 Eventbrite endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Eventbrite in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Eventbrite%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`eventbrite/city-events`](../models/eventbrite/city-events.md) | List public events in an Eventbrite city by location slug, with optional filtering by category and search keyword. | from $0.002459 per run, depending on parameters |
| [`eventbrite/city-featured-events`](../models/eventbrite/city-featured-events.md) | List featured events from specific city page sections on Eventbrite, including top, nearby, free, or nightlife listings. | from $0.002459 per run, depending on parameters |
| [`eventbrite/city-venues`](../models/eventbrite/city-venues.md) | List venues hosting events in a specified city, including addresses, geographic coordinates, and associated event listings. | from $0.045 per run, depending on parameters |
| [`eventbrite/event-categories`](../models/eventbrite/event-categories.md) | List the predefined event categories used by Eventbrite, including their internal slugs, display names, and rankings. | from $0.0045 per run, depending on parameters |
| [`eventbrite/event-detail`](../models/eventbrite/event-detail.md) | Look up full details for an individual Eventbrite event using its event ID or URL. Returns venue location, dates and times in UTC, ticket… | from $0.001 per run, depending on parameters |
| [`eventbrite/events-by-date`](../models/eventbrite/events-by-date.md) | List Eventbrite events happening within relative timeframes such as today, this weekend, or this month. Filter listings by location slug,… | from $0.002459 per run, depending on parameters |
| [`eventbrite/free-events`](../models/eventbrite/free-events.md) | List free events on Eventbrite by location, category, and keyword. Returns event schedules, venue names, street addresses, and ticket links. | from $0.002459 per run, depending on parameters |
| [`eventbrite/free-events-by-date`](../models/eventbrite/free-events-by-date.md) | List free Eventbrite events filtered by date range, location, category, or keyword. Returns venue addresses, geographic coordinates, start… | from $0.002459 per run, depending on parameters |
| [`eventbrite/nearby-cities`](../models/eventbrite/nearby-cities.md) | List neighboring cities with active Eventbrite events based on a specified city location slug. | from $0.0045 per run, depending on parameters |
| [`eventbrite/online-events`](../models/eventbrite/online-events.md) | List public virtual events on Eventbrite with options to filter by category and search keywords. | from $0.002459 per run, depending on parameters |
| [`eventbrite/organizer-collections`](../models/eventbrite/organizer-collections.md) | List public event collections curated by an Eventbrite organizer using their organizer ID or profile URL. | from $0.002459 per run, depending on parameters |
| [`eventbrite/organizer-detail`](../models/eventbrite/organizer-detail.md) | Get profile information, audience metrics, and event counts for an Eventbrite organizer using their organizer ID or profile URL. | from $0.002876 per run, depending on parameters |
| [`eventbrite/organizer-events`](../models/eventbrite/organizer-events.md) | List events hosted by an Eventbrite organizer using their profile ID or URL. | from $0.002459 per run, depending on parameters |
| [`eventbrite/popular-cities`](../models/eventbrite/popular-cities.md) | List featured Eventbrite cities along with their location slugs and rankings. Accepts an optional limit parameter to restrict the count of… | from $0.0045 per run, depending on parameters |
| [`eventbrite/search`](../models/eventbrite/search.md) | Search Eventbrite events by keyword and location, with title, date, venue, price, organizer and event link. | $0.01 per call |
| [`eventbrite/top-organizers`](../models/eventbrite/top-organizers.md) | List popular event organizers and their follower counts for a specified city. Provide a formatted city slug to retrieve ranked organizer… | from $0.023041 per run, depending on parameters |
| [`eventbrite/trending-searches`](../models/eventbrite/trending-searches.md) | List popular search queries and ranking scores for a specific city on Eventbrite using a localized city slug. | from $0.0045 per run, depending on parameters |

## Quick start

[Preview `eventbrite/city-events` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eventbrite%2Fcity-events) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/city-events", "city": "ny--new-york"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
