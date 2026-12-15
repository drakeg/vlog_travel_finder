# Filming Planner — phase 1 MVP

Route: `/filming-planner`

The first phase adds a responsive, publicly accessible, client-side filmmaking
workspace to the existing Vlog Travel Finder Flask application.

## Available now
- Starting location and date.
- Flexible time presets (after lunch, morning, afternoon, all day, exact).
- Leave time, hard return time and adjustable contingency buffer.
- Walking preference and weather/other constraint notes.
- Map search links for filming categories around the entered location.
- Manually selected, reorderable and removable filming stops.
- A Google Maps directions handoff for the selected stops and return.
- Video title, opening hook, production shot checklist and field notes.
- Printer-friendly sheet with browser **Print / Save PDF**.
- Optional save/reload in browser localStorage on the same device.

## Scheduling improvement (phase 1.1)
- Enter an estimated drive time per route leg, including the final return leg.
- Give each included stop a filming duration (default 45 minutes).
- See estimated arrival and filming windows and a calculated return time.
- The planner highlights schedules that do not fit after the return buffer.
- Duration and travel estimates persist in device-local saved plans.

These estimates are **manual** and do not represent live traffic or route-specific drive times. They should be updated from the mapping provider's ETA before departure.

## Important limitations
This phase does **not** automatically verify live availability, driving times,
opening hours, events, weather, or accessibility. Category buttons open map
searches; they are not AI-ranked place recommendations. The map handoff uses
Google Maps directions; it does not compute ETAs or optimize stop order.

The print feature saves PDF through the browser's print-to-PDF functionality;
the backend does not yet stream a directly downloaded PDF attachment. The
saved plan is local to the device/browser, not associated with a user account.

## Suggested next increments
1. User-owned persistent filming plans, reusable shot templates and a trip link.
2. Place candidate search using geocoding/places provider, with provenance,
   hours and access status; keep unknowns explicit.
3. Route matrices and duration-aware itinerary optimization, with hard return
   constraint and configurable weather/walking rules.
4. Weather/daylight forecasts, event times, cold/wind risk and filming constraints.
5. Server-side PDF download, map QR codes, printable field checklist.
6. Link filming plans to shot assets and published Mad Mallards Adventures videos.
7. Support Cloudflare-friendly deployment and zero-cost/low-cost provider options.

No third-party geolocation or AI keys are needed to operate this MVP.


## Catalog discovery — Sprint 47
- Search existing Vlog Travel Finder places by city directly from the Filming Planner.
- Review a place's recorded category and a suggested content angle, and add it to the shoot itinerary in one click.
- Selected catalog places retain their catalog ID in the browser plan to support future saved-trip integration.
- This is **not** a live POI provider, distance calculation, or opening-hours verification. Cities absent from the existing database will not return suggestions. Use the manual stop field as a fallback.
- Public access follows the existing places visibility rule; no new account, database, service, or API key is required.


## Planned OpenStreetMap integration — Sprint 48 foundation

An internal OpenStreetMap Overpass adapter is being added as a separately testable service. It accepts explicit latitude/longitude and an **operator-configured** endpoint, returns attributable named POIs and category-level filming ideas, skips private/no-access listings and sorts by straight-line distance. It now powers the optional coordinate-based nearby search in the planner when an operator enables and configures a provider. It does not geocode text locations and is disabled by default. Straight-line distance is not driving time.

The adapter does not contact a public service by default. A 15-minute per-process cache and a 15-second per-process query guard are *not* sufficient for deployment-wide quotas in multi-worker installations. Before turning on a shared public endpoint in production, implement shared caching/global rate enforcement and follow the relevant OSM provider usage policy. See https://wiki.openstreetmap.org/wiki/Overpass_API and https://operations.osmfoundation.org/policies/nominatim/.

Keep catalog discovery and manual destinations as fully functional fallbacks. No external provider should receive location data without the user initiating and understanding the request.


## Optional nearby discovery in the planner

The OpenStreetMap search button accepts manually entered latitude and longitude (15 km straight-line search radius). It is offered alongside city-based catalog search. It runs **only after explicit user action** and requires a signed-in user. Search coordinates are sent to the operator-configured external provider; do not enter a private/home location unless comfortable sharing it.

To enable with a provider you operate or are permitted to use, set `FILMING_LIVE_DISCOVERY_ENABLED=true`, `FILMING_OVERPASS_URL=https://your-overpass-provider/.../interpreter`, and an identifying `FILMING_OSM_USER_AGENT`. Docker Compose forwards these optional settings from `.env`. Without configuration, the app responds with a friendly unavailable state; catalog and manual workflows remain usable.

Shared public Overpass servers are *not* unrestricted production infrastructure. The in-process cache and throttle do not implement application-wide limits across multiple workers. Use an operator-managed rate-limiting proxy/shared cache or self-hosted instance for production and follow the upstream service's policy. The next step is convenient opt-in place-name geocoding with appropriate provider licensing, global quotas, and privacy controls. **Neither OSM straight-line distances nor manual travel minutes are actual driving ETAs.**


### Exact-name location resolution API (Sprint 48 increment)

`GET /filming-planner/resolve-location?location=<name>` is an authenticated, catalog-only endpoint for resolving an exact saved place name into its stored coordinates. It returns a bounded list of matches with source attribution, never guesses a city center, and does not contact an external geocoding service. This is a backend foundation; a user-facing location picker and policy-compliant free-text geocoding remain outstanding in issue #282. External nearby discovery remains separately opt-in and disabled by default.


### Explicit-consent location geocoding

When enabled by an operator, authenticated users can type a city, address or landmark and explicitly consent before sending it to the configured Nominatim-compatible provider. Selecting a result only fills coordinates; nearby discovery remains a separate click. The route is disabled by default and returns at most five results with OpenStreetMap attribution. It uses a 15-minute process cache and one-request-per-second process guard; multi-worker deployments still require shared gateway/cache and provider quota controls.

Set `FILMING_GEOCODING_ENABLED=true` and `FILMING_GEOCODING_URL` only for a permitted provider. No paid service or API key is introduced.

### Saved destination location picker

In the Filming Planner, enter the **exact name** of an existing Vlog Travel Finder destination in “Use coordinates from a saved destination”, click **Find saved place**, and select the correct result. The planner fills the nearby-search latitude and longitude from the stored catalog record. It does **not** automatically call an external provider; clicking **Search nearby on OpenStreetMap** is a separate opt-in step and still requires a configured provider. This is not general address or city geocoding; unknown names and records without coordinates must use manual entry.


### Partial-name catalog lookup

Saved destination lookup now accepts a **part of a place name**, case-insensitively, with a bounded result list. Exact name matches rank first; SQL wildcard characters in user input are treated literally. The lookup only returns catalog records with coordinates, does not guess city centers or address locations, and never sends the typed name to an external service. The user must still select a matching place and explicitly initiate any nearby provider search.
