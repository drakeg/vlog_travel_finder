# Sprint Process

## Purpose

Sprints provide a lightweight planning and delivery boundary. The goal is traceability and predictable completion, not ceremony.

Each sprint should answer:

- What user or operator outcome are we delivering?
- Which issues are in scope?
- What must be true before work starts?
- What tests and documentation are required?
- What marks the sprint complete?

## Sprint naming

Use sequential names: `Sprint 1`, `Sprint 2`, and so on.

For larger sprints, individual work items may optionally use `Sxx-Dyy` identifiers, for example `S03-D02`, when that improves tracking.

Do not renumber historical work merely to fit the current process.

## Retrospective baseline: Sprint 0

The work merged immediately before formal sprint documentation is treated as **Sprint 0 — Baseline hardening and travel planning**.

Representative completed work includes:

- GitHub Actions pytest coverage on Python 3.12 and 3.13;
- Google Maps links for places;
- vlog-status filtering and result sorting;
- Docker Compose local development and testing;
- CSV export and import for place data;
- member Saved Places;
- private named trip lists.

Sprint 0 establishes the technical and process baseline for subsequent numbered sprints.

## Sprint planning

A sprint should have a short planning issue or clearly identified parent issue containing:

- sprint goal;
- in-scope issues;
- explicit out-of-scope items where ambiguity exists;
- dependencies and prerequisites;
- schema/migration expectations;
- testing expectations;
- documentation expectations;
- security/authorization considerations;
- deployment or external-service considerations.

Keep the sprint small enough that all accepted work can be merged, tested, documented, and closed as a coherent unit.

## Readiness gate

Work is ready to enter a sprint when:

- the problem and expected outcome are clear;
- acceptance criteria are testable;
- known dependencies are identified;
- data migration needs are understood;
- external services, credentials, cost, or infrastructure requirements are called out;
- security-sensitive behavior has an explicit test plan;
- there is no known blocker that makes implementation speculative.

## During the sprint

- Keep the issue tracker accurate as scope changes.
- Prefer focused PRs that close one issue or one coherent slice of an issue.
- Update tests and documentation in the same PR as behavior changes.
- Fix CI regressions before beginning unrelated follow-on work.
- Avoid silently expanding sprint scope. New ideas should become issues for a later sprint unless required to complete or safely operate current work.
- Keep migrations forward-safe and non-destructive unless explicitly approved.

## Definition of done for a work item

A work item is done only when:

- acceptance criteria are satisfied;
- code is merged to `main`;
- required CI is green;
- tests cover the changed behavior and important failure/authorization paths;
- documentation is updated;
- database migrations are included and tested when applicable;
- linked issues are closed or updated accurately;
- no unresolved merge conflicts or known release-blocking regressions remain.

## Definition of done for a sprint

A sprint is complete when every committed item is either:

1. merged and done under the criteria above; or
2. explicitly moved out of the sprint with the tracker updated.

The sprint closeout should record:

- what shipped;
- deferred items;
- notable migration/configuration changes;
- known follow-up work.

Do not mark a sprint complete solely because code was written.

## Maintenance work

Small dependency updates, documentation corrections, and urgent production fixes do not need to wait for a sprint boundary. They still follow testing, review, and issue/PR hygiene rules.

## Future sprint record

### Sprint 48 — Filming planner nearby discovery

Status: Implementation complete; review/CI pending.

Shipped in this increment:

- authenticated, explicit-consent location geocoding through an operator-configured Nominatim-compatible endpoint;
- bounded five-result geocoding, attribution, process cache and request guard;
- coordinate handoff from selected geocoding results into separately initiated Overpass nearby discovery;
- offline route, service, authorization, consent, attribution and cache regression coverage;
- Docker/Compose configuration remains disabled by default and supports free provider operation.

Deferred: deployment-wide shared gateway quotas and persistent user-owned filming plans.

Add concise sprint closeouts below this heading as formal sprints complete.

### Sprint 1 — Trip planning usability

Status: Complete

Planning issue: #110

Shipped:

- trip-level planning notes;
- persistent ordered trip stops;
- deterministic backfill of existing stop order;
- append-to-end behavior for new stops;
- ownership-scoped up/down reordering;
- numbered stop presentation;
- regression coverage for notes, ordering, boundaries, ownership, and migration.

Deferred:

- route optimization;
- maps API integration;
- distance/time calculations;
- shared or collaborative trips;
- paid external services.

### Sprint 2 — Itinerary details

Status: Complete

Planning issue: #113

Shipped:

- optional trip start/end dates;
- malformed and reversed date-range validation;
- private per-stop planning notes;
- ownership-scoped stop-note updates;
- schema, validation, persistence, and authorization regression coverage.

Deferred:

- route optimization;
- travel-time calculations;
- calendar synchronization;
- shared or collaborative trips;
- paid external services.

### Sprint 3 — Stop scheduling

Status: Complete

Planning issue: #116

Shipped:

- optional planned date/time on trip stops;
- server-side date/time validation;
- enforcement of configured trip date ranges;
- ownership-scoped scheduling edits;
- scheduled date/time display on ordered stops;
- migration and regression coverage for scheduling behavior.

Deferred:

- automatic route optimization;
- travel-time calculations;
- calendar synchronization;
- shared or collaborative trips;
- paid external services.

### Sprint 4 — Day-by-day itinerary view

Status: Complete

Planning issue: #119

Shipped:

- chronological day grouping for scheduled stops;
- manual stop order preserved within each day;
- a separate unscheduled section;
- overall stop sequence numbering retained;
- existing stop controls preserved;
- improved empty itinerary behavior;
- regression coverage for grouping, ordering, controls, unscheduled stops, and empty states.

Deferred:

- automatic route optimization;
- travel-time calculations;
- calendar synchronization;
- shared or collaborative trips;
- paid external services.

### Sprint 5 — Printable itinerary export

Status: Complete

Planning issue: #122

Shipped:

- ownership-scoped print-friendly itinerary view;
- downloadable plain-text itinerary;
- shared grouping/order logic across editable and export views;
- trip dates/notes and stop schedule/notes/location details in exports;
- addresses and Google Maps URLs when available;
- editing controls excluded from the print view;
- auth, ownership, representative-content, and empty-trip regression coverage.

Deferred:

- PDF generation;
- direct calendar synchronization;
- route optimization;
- shared or collaborative trips;
- paid external services.

### Sprint 6 — Calendar export

Status: Complete

Planning issue: #125

Shipped:

- ownership-scoped iCalendar (.ics) export;
- one VEVENT per scheduled stop;
- all-day events for date-only stops;
- floating local-time events for timed stops;
- stop notes, location text, and Google Maps URLs when available;
- safe iCalendar text escaping;
- valid calendars when no stops are scheduled;
- auth, ownership, formatting, escaping, and no-event regression coverage.

Deferred:

- direct Google Calendar or Outlook synchronization;
- reminders/notifications;
- route optimization;
- shared or collaborative trips;
- paid external services.

### Sprint 7 — Trip duplication

Status: Complete

Planning issue: #128

Shipped:

- ownership-scoped trip duplication;
- copied trip metadata and all stop memberships;
- preserved stop order, notes, schedules, and dates;
- clear "(Copy)" default naming;
- independent source and duplicate records;
- populated-trip, empty-trip, independence, and cross-user regression coverage.

Deferred:

- shared templates across users;
- public trip templates;
- automatic date shifting;
- route optimization;
- paid external services.

### Sprint 8 — Saved places to trips

Status: Complete

Planning issue: #131

Shipped:

- owned-trip selection on Saved Places;
- single-place add-to-trip workflow;
- bulk saved-place add-to-trip workflow;
- append-after-existing-stop ordering;
- duplicate membership skipping;
- ownership enforcement;
- regression coverage for single add, bulk add, ordering, duplicates, ownership, and empty states.

Deferred:

- drag-and-drop trip building;
- shared or collaborative trips;
- automatic route optimization;
- paid external services.

### Sprint 9 — Anonymous preview authorization hardening

Status: Complete

Planning issue: #135

Shipped:

- anonymous-preview sessions treated as unauthenticated by login_required;
- private Saved Places and Trips GET routes blocked during preview;
- member-only mutations and exports blocked during preview;
- admin-only Stop Preview preserved;
- normal authenticated access preserved;
- representative GET/POST and preview-exit regression coverage.

Deferred:

- CSRF protection;
- session backend replacement;
- role-system redesign;
- shared or collaborative trips.

### Sprint 10 — CSRF protection

Status: Complete

Planning issue: #140

Shipped:

- per-session CSRF tokens and constant-time validation for unsafe requests;
- public, member, auth, and admin POST-form token fields;
- explicit HTTP 400 for invalid or missing tokens;
- dedicated regression tests, with general route tests isolated from CSRF mechanics;
- production and testing documentation.

Deferred:

- API-key authentication;
- OAuth;
- session backend replacement;
- same-origin API redesign.

### Sprint 11 — Place finder pagination

Status: Complete

Planning issue: #143

Shipped:

- 24-result place-finder pages instead of a silent 200-place cap;
- total-result counting after filters;
- persistent search, location, category, vlog-status, and sort parameters;
- deterministic ordering across page boundaries;
- safe handling of invalid and out-of-range page numbers;
- saved-state lookup scoped to displayed results;
- accessible pagination controls;
- regression coverage for 200+ results, boundaries, ties, filters, empty results, and saved indicators.

Deferred:

- infinite scroll;
- new external map APIs;
- schema migrations.

### Sprint 12 — Session cookie hardening

Status: Complete

Planning issue: #147

Shipped:

- explicit HttpOnly session cookies;
- explicit SameSite=Lax session cookies;
- configurable Secure cookies for HTTPS deployments;
- predictable boolean environment parsing;
- cookie-attribute regression tests;
- .env.example and configurable Compose runtime settings, including the host port;
- documented production and local-development behavior.

Deferred:

- server-side session storage;
- OAuth;
- MFA;
- reverse-proxy TLS termination configuration.

### Sprint 13 — HTTP security headers

Status: Complete

Planning issue: #150

Shipped:

- nosniff, SAMEORIGIN, referrer, and browser permissions response headers;
- opt-in HTTPS HSTS with configurable max-age;
- regression tests, Compose/.env.example settings and deployment documentation.

Deferred:

- Content-Security-Policy rollout;
- reverse-proxy TLS configuration;
- Subresource Integrity management;
- CDN configuration.

### Sprint 14 — Production configuration guardrails

Status: Complete

Planning issue: #154

Shipped:

- production startup validation behind APP_ENV=production;
- rejection of weak, placeholder, or too-short signing secrets;
- mandatory CSRF and Secure session cookies in production;
- production debug-mode rejection;
- preserved local/test defaults outside production;
- regression coverage plus Compose, .env.example, and README guidance.

Deferred:

- TLS termination setup;
- secret rotation automation;
- authentication redesign.

### Sprint 15 — Date-shifted trip duplication

Status: Complete

Planning issue: #157

Shipped:

- optional new start date on trip duplication;
- same-offset shifting of copied trip start/end dates;
- same-offset shifting of scheduled stop dates while preserving times;
- unchanged unscheduled stops and one-click duplication behavior;
- validation preventing partial copies for invalid shift requests;
- forward/backward shift and validation regression coverage.

Deferred:

- time-zone conversion;
- route optimization;
- holiday-aware scheduling;
- shared/public templates.

### Sprint 16 — Daily Google Maps routes

Status: Complete

Planning issue: #160

Shipped:

- Google Maps driving URLs for scheduled itinerary days;
- manual stop order preserved as origin, waypoints, and destination;
- coordinate-first routing with address fallback;
- safe exclusion of unroutable stops;
- route actions only when at least two routable stops remain;
- no Maps API key, paid service, or server-side route request;
- route-generation and itinerary UI regression coverage.

Deferred:

- Google Directions API calls;
- automatic route optimization;
- distance/time calculations;
- traffic-aware routing;
- paid external services.

### Sprint 17 — Bulk itinerary scheduling

Status: Complete

Planning issue: #163

Shipped:

- selectable itinerary stops;
- bulk planned-date assignment and clearing;
- preservation of planned times, order, and notes;
- atomic trip-range validation;
- safe handling of invalid/non-member stop IDs;
- ownership enforcement;
- assign, clear, range, ordering, and ownership regression coverage.

Deferred:

- bulk time assignment;
- drag-and-drop between days;
- automatic route optimization;
- shared/collaborative trips.

### Sprint 18 — Sequential itinerary timing

Status: Complete

Planning issue: #167

Shipped:

- sequential planned-time assignment for selected stops;
- manual stop order used for generated times;
- preserved planned dates, notes, and positions;
- interval validation from 5 through 720 minutes;
- atomic malformed/overflow rejection before updates;
- cross-user protection and safe non-member ID handling;
- ordering, preservation, overflow, validation, and ownership regression coverage.

Deferred:

- automatic travel-time calculation;
- Google Directions API calls;
- overnight itinerary timing;
- drag-and-drop scheduling.

### Sprint 19 — Copy selected stops between trips

Status: Complete

Planning issue: #170

Shipped:

- copying selected itinerary stops to another owned trip;
- source-order append behavior after existing target stops;
- duplicate membership skipping;
- notes and planned-time preservation;
- target-range validation for copied planned dates;
- incompatible copied dates cleared without touching source data;
- independent ownership checks for source and target trips;
- ordering, duplicate, schedule-compatibility, independence, and cross-user regression coverage.

Deferred:

- moving/removing source stops;
- cross-user trip sharing;
- automatic date shifting;
- route optimization.

### Sprint 20 — Trip checklist

Status: Complete

Planning issue: #173

Shipped:

- private per-trip checklist items;
- add, complete/incomplete toggle, and delete actions;
- completed/remaining counts;
- deterministic creation ordering;
- ownership enforcement on every checklist mutation;
- non-destructive SQLite schema version 12;
- CRUD, toggle, count, ordering, blank-item, ownership, and migration regression coverage.

Deferred:

- shared checklists;
- recurring checklist templates;
- due dates/reminders;
- attachments.

### Sprint 21 — Checklist-aware trip duplication

Status: Complete

Planning issue: #176

Shipped:

- checklist text copied with duplicated trips;
- checklist order preserved;
- copied checklist completion state reset to incomplete;
- source checklist state left unchanged;
- standard and date-shifted duplication both supported;
- empty checklist behavior preserved;
- order, reset, source-independence, date-shift, and empty-state regression coverage.

Deferred:

- cross-user checklist sharing;
- checklist templates independent of trips;
- due dates/reminders;
- partial checklist selection during duplication.

### Sprint 22 — Reuse checklists across trips

Status: Complete

Planning issue: #179

Shipped:

- checklist import from another owned trip;
- source-order append behavior;
- imported items reset to incomplete;
- case-insensitive duplicate task skipping;
- source and existing target state preserved;
- clear empty/no-new-items result messaging;
- independent ownership checks for source and target trips;
- order, duplicate, reset, independence, ownership, and empty-source regression coverage.

Deferred:

- global checklist templates;
- cross-user checklist sharing;
- due dates/reminders;
- partial source-item selection.

### Sprint 23 — Checklist due dates

Status: Complete

Planning issue: #184

Shipped:

- optional checklist due dates;
- set, replace, and clear due-date actions;
- overdue and due-today status for incomplete items;
- completed items excluded from overdue status;
- checklist creation order preserved;
- due dates reset on cross-trip duplicate/import workflows;
- non-destructive SQLite schema version 13;
- set/clear, overdue, completion, ownership, copy/import reset, and migration regression coverage.

Deferred:

- notifications/reminders;
- recurring tasks;
- time-of-day deadlines;
- shared checklists.

### Sprint 24 — Trip preparation overview

Status: Complete

Planning issue: #187

Shipped:

- checklist completed/total progress on the Trips overview;
- remaining preparation-task counts;
- overdue incomplete-task counts and highlighting;
- completed past-due tasks excluded from overdue counts;
- quiet presentation for trips without checklist items;
- grouped checklist aggregation without N+1 queries;
- existing trip ordering and controls preserved;
- progress, overdue, no-checklist, and ownership regression coverage.

Deferred:

- notifications/reminders;
- reordering trips;
- shared trips;
- calendar integration.

### Sprint 25 — Trip preparation filters

Status: Complete

Planning issue: #190

Shipped:

- All, Overdue, Incomplete, Complete, and No checklist filters;
- All as the safe default with unknown values falling back to All;
- existing trip ordering preserved inside filtered results;
- existing grouped checklist status reused without N+1 queries;
- trip creation and existing controls preserved;
- clear empty-state messaging for filtered results;
- all-state, ordering, fallback, empty-state, and ownership regression coverage.

Deferred:

- saved filter preferences;
- trip search;
- date-range filtering;
- reordering trips.

### Sprint 26 — Trip search

Status: Complete

Planning issue: #193

Shipped:

- search by trip name and notes;
- case-insensitive matching;
- blank/whitespace search treated as no search;
- search composed with preparation filters;
- existing trip order preserved;
- active query retained in search controls and filter links;
- clear empty-state messaging;
- ownership scoping preserved;
- name/notes, case, filter-composition, ordering, blank, empty-state, and ownership regression coverage.

Deferred:

- full-text indexing;
- fuzzy matching;
- saved searches;
- date-range filtering.

### Sprint 27 — Trip date filters

Status: Complete

Planning issue: #196

Shipped:

- All dates, Upcoming, Active, Past, and Undated filters;
- consistent handling for start-only and end-only trip dates;
- composition with trip search and preparation filters;
- existing trip ordering preserved;
- active search/preparation/date selections retained in the UI;
- unknown date-filter values fall back to All dates;
- clear empty-state messaging;
- state, one-sided-date, composition, ordering, fallback, empty-state, and ownership regression coverage.

Deferred:

- arbitrary custom date ranges;
- saved filter preferences;
- calendar sync;
- trip reordering.

### Sprint 28 — Trip sorting

Status: Complete

Planning issue: #199

Shipped:

- Newest, Oldest, Start date, Name A-Z, Name Z-A, and Preparation urgency sorting;
- Newest as the default;
- active search, preparation, and date filters retained while sorting;
- undated trips placed last for start-date sorting;
- preparation urgency ordered overdue, incomplete, complete, then no checklist;
- deterministic tie behavior;
- unknown sort values fall back to Newest;
- all-sort, tie-breaking, composition, fallback, and ownership regression coverage.

Deferred:

- drag-and-drop trip ordering;
- persisted per-user sort preference;
- custom multi-column sorting;
- database-level pagination.

### Sprint 29 — Trips pagination

Status: Complete

Planning issue: #202

Shipped:

- 24 trips per page;
- pagination applied after search, preparation/date filtering, and sorting;
- q, prep, date, and sort parameters preserved in pagination links;
- current page, total pages, and filtered trip count displayed;
- invalid, negative, zero, and overly large pages safely clamped;
- deterministic ordering preserved across pages;
- trip creation and existing controls unchanged;
- page-boundary, parameter-preservation, clamping, filtered/sorted, and ownership regression coverage.

Deferred:

- user-configurable page size;
- infinite scrolling;
- database-level pagination;
- persisted page position.

### Sprint 30 — Trip archiving

Status: Complete

Planning issue: #206

Shipped:

- schema-versioned trip archived flag;
- owner-only archive and restore actions;
- archived trips hidden from the default Trips view;
- Active trips, Archived trips, and All trips visibility options;
- visibility composed with search, preparation/date filters, sorting, and pagination;
- active controls preserved across links;
- archived trips remain directly accessible to their owner;
- duplicating an archived trip creates an active copy;
- non-destructive SQLite schema version 14;
- archive/restore, visibility, composition, direct-access, duplication, migration, and ownership regression coverage.

Deferred:

- automatic archival;
- bulk archive/restore;
- soft-deleted checklist items;
- archive retention policies.

### Sprint 31 — Bulk trip archive actions

Status: Complete

Planning issue: #209

Shipped:

- per-trip selection checkboxes on the Trips overview;
- bulk archive and restore actions for selected owned trips;
- invalid/non-owned IDs ignored without authorization leaks;
- unrelated trip content/state preserved;
- current visibility/search/filter/sort/page context retained;
- clear no-selection and changed-count messages;
- pagination behavior preserved;
- multi-select, no-selection, invalid-ID, ownership, context, and mixed-state regression coverage.

Deferred:

- bulk delete;
- select-all across every page;
- automatic archival rules;
- background actions.

### Sprint 32 — Configurable Trips page size

Status: Complete

Planning issue: #212

Shipped:

- selectable 12, 24, 48, and 96 trips-per-page options;
- 24 retained as the default;
- invalid/unsupported values fall back to 24;
- page size preserved across search, preparation/date filters, sorting, visibility, and pagination;
- page size preserved across bulk archive/restore return context;
- safe page clamping after page-size changes;
- ownership scoping preserved;
- option, fallback, context, clamping, bulk-action, and ownership regression coverage.

Deferred:

- arbitrary custom page sizes;
- infinite scrolling;
- persisted per-user preference;
- database-level pagination.

### Sprint 33 — Current-page trip selection controls

Status: Complete

Planning issue: #216

Shipped:

- Select all on this page control;
- Clear selection control;
- selection limited to current-page trip checkboxes;
- client-side selection changes until an existing bulk action is submitted;
- existing bulk archive/restore authorization preserved;
- pagination, search, filters, sorting, visibility, and page size unchanged;
- keyboard-accessible, clearly labeled controls;
- rendered-control, current-page checkbox, and empty-state regression coverage.

Deferred:

- select all across every page;
- persisted selections across pagination;
- bulk delete;
- new server-side bulk operations.

### Sprint 34 — Bulk checklist completion

Status: Complete

Planning issue: #220

Shipped:

- per-item checklist selection;
- Select all and Clear selection controls;
- bulk mark selected complete;
- bulk mark selected incomplete;
- current-owned-trip scoping for all selected items;
- invalid/cross-trip IDs ignored safely;
- checklist text, due dates, and order preserved;
- clear no-selection and changed-count messages;
- existing single-item toggle, due-date, and delete controls preserved;
- complete/incomplete, mixed-state, invalid-ID, ownership, no-selection, and metadata-preservation regression coverage.

Deferred:

- bulk checklist delete;
- cross-trip bulk actions;
- checklist templates;
- background reminders.

### Sprint 35 — Reusable checklist templates

Status: Complete

Planning issue: #223

Shipped:

- user-owned reusable checklist templates and ordered template items;
- non-destructive SQLite schema version 15;
- saving an owned trip checklist as a named template;
- applying an owned template to an owned trip;
- stable template item order;
- applied items reset to incomplete with no due dates;
- case-insensitive duplicate skipping;
- source template and trip checklist state preserved;
- ownership enforcement;
- migration, save/apply, order, duplicate, reset-state, ownership, and empty/no-new-items regression coverage.

Deferred:

- editing template items after creation;
- sharing templates between users;
- template due dates;
- template categories/tags.

### Sprint 36 — Manage reusable checklist templates

Status: Complete

Planning issue: #230

Shipped:

- owner-only checklist template management page;
- template listing, renaming, and deletion with confirmation;
- add, edit, delete, and reorder template items;
- case-insensitive duplicate prevention and validation feedback;
- existing applied trip checklists remain independent of template changes;
- ownership and CSRF enforcement on management actions;
- CRUD, ordering, duplicate, validation, ownership, CSRF, empty-state, and trip-independence regression tests.

Merged PR: #233

Deferred:

- sharing templates between users;
- template due dates, reminders, and categories;
- paid external APIs.


### Sprint 37 — Bulk checklist cleanup

Status: Complete

Planning issue: #241

Merged implementation PR: #246 (Tests workflow passed)

Shipped:

- bulk delete selected checklist items on an owned trip with explicit browser confirmation and server-side confirmation marker;
- scope deletion to the current user's trip, ignoring invalid, duplicate, and cross-trip IDs;
- preserve all unselected checklist item data and order;
- show empty-selection and changed-count feedback;
- retain existing bulk completion and single-item controls;
- regression tests for confirmation, selection, metadata preservation, invalid IDs, and ownership.

Deferred:

- cross-trip deletion;
- undo/trash and retention;
- background jobs.


### Sprint 38 — Checklist bulk delete usability and safety

Status: Complete

Planning issue: #248

Merged implementation PR: #252 (Tests workflow passed)

Shipped:

- announce selected checklist item counts with an accessible live region;
- update the count when items are selected, cleared, or toggled;
- prevent empty-selection submissions and provide a clear irreversible-action confirmation;
- retain server-side confirmation, CSRF, and ownership checks;
- add regression coverage for confirmation and selection controls.

Deferred:

- undo/trash;
- cross-trip bulk operations.


### Sprint 39 — Checklist template duplication

Status: Complete

Planning issue: #254

Merged implementation PR: #256 (Tests workflow passed)

Shipped:

- duplicate an owned checklist template under a distinct, nonempty, case-insensitive unique name;
- copy item text and order into new records, including empty templates;
- preserve the original and previously applied trip checklists;
- enforce login, owner scoping, and existing CSRF protection;
- test independent copies, name validation, ownership, and empty templates.


### Sprint 40 — Checklist template JSON import/export

Status: Complete

Planning issue: #259

Merged implementation PR: #261 (Tests workflow passed)

Shipped:

- export only the current user's templates as versioned JSON with ordered text items;
- import validated version 1 JSON, skipping case-insensitive duplicate names;
- reject invalid payloads atomically with 1 MB, 100-template, and 500-item-per-template limits;
- preserve ownership and existing CSRF protections;
- test round trips, isolation, duplicate handling, and invalid payloads.


### Sprint 41 — Checklist template JSON import preview

Status: Complete

Planning issue: #263

Merged implementation PR: #264 (Tests workflow passed)

Shipped:

- validate uploaded JSON without saving records;
- report per-template imports and case-insensitive duplicate skips;
- summarize template and item counts;
- share validation and size limits with actual import;
- test preview read-only behavior and invalid payload rejection.


### Sprint 42 — Checklist template import confirmation

Status: Complete

Planning issue: #266

Merged implementation PR: #267 (Tests workflow passed)

Shipped:

- require explicit confirmation after a read-only preview;
- show per-template import/skip decisions and item counts;
- sign confirmation data with a 15-minute expiry and session-bound one-time nonce;
- revalidate schema, size, and owner-specific name conflicts at confirmation;
- test replay, tampering, cancellation, and confirmation behavior.


### Sprint 43 — Checklist template import confirmation hardening

Status: Complete

Planning issue: #269

Merged implementation PR: #270 (Tests workflow passed)

Shipped:

- store pending import payloads in private server-side instance files instead of signed form fields;
- use short-lived, session-bound, one-time confirmation tokens;
- invalidate prior previews and support explicit cancellation;
- revalidate pending data before import and test security boundaries.


### Sprint 44 — Durable and concurrency-safe pending checklist imports

Status: Complete

Planning issue: #272

Merged implementation PR: #273 (Tests workflow passed)

Shipped:

- atomically claim pending uploads to prevent concurrent duplicate imports;
- reject expired uploads and clean up abandoned pending files;
- allow configurable shared pending-upload storage for multiple application workers;
- test expiration, cleanup, replay, and concurrent claim behavior.


### Sprint 45 — Checklist import resilience and operational hardening

Status: Complete

Merged PRs: #276 and #277 (Tests workflow passed)

Planning issue: #275

Scope:

- handle pending-import directory and write failures without server errors;
- clean up partially written files on preview failure;
- tolerate cleanup permission errors and avoid partial database writes;
- test injected storage failures and confirm graceful user feedback.


### Sprint 46 — Filming planner schedule feasibility

Status: Complete

Merged implementation PR: #279 (Tests workflow passed)

Scope:

- capture filming durations and estimated travel time between stops;
- estimate return time against a user-provided deadline and contingency buffer;
- retain timing inputs in browser saves;
- add route smoke coverage and planning documentation.


### Sprint 47 — Filming destination discovery from existing places

Status: Complete

Merged PR: #290 (GitHub Actions Tests passed)

Planning issue: #281

Scope:

- search Vlog Travel Finder's real existing destination records by city;
- show the provenance, creator-oriented filming angle and unverified live details;
- add a discovered place to the existing stop builder without duplicate entries;
- test catalog filtering, invalid queries and existing access restrictions.

Next planned increments: OpenStreetMap place discovery #282, route timing #283, conditions #284, optimization #285, professional PDFs #286, account-saved plans #287, creator tools #288, free hosting #289.


### Sprint 48 — OpenStreetMap nearby discovery integration

Status: In progress

Planning issue: #282

First increment: Build a bounded, opt-in Overpass adapter with source attribution, category-level filming rationales, distance sorting, cache/rate guard and offline tests. No public server is hardcoded, and the existing catalog remains the default experience. Follow-up: explicit-consent geocoding and UI integration, with deployment-wide quota controls if a shared public server is used.


### Sprint 48 — README badges and repository standards maintenance

Status: In progress (documentation maintenance alongside filming discovery #282)

Scope: inspect the verified stack, workflows, license and releases; implement consistent README technology and dynamic CI/activity badges; document maintenance in AGENTS.md and CONTRIBUTING.md; add a no-dependency CI validation check. Do not claim an unverified release, license, security workflow, or deployment. Track this as routine sprint maintenance, independent of the geocoding provider feature PR.

### Sprint 49 — Route duration foundation (#283)

Status: In progress. Add an offline-tested, operator-configured OSRM adapter for ordered round-trip legs. No public endpoint or user-facing requests by default. UI consent, shared quotas, caching and manual override integration remain follow-up work.
