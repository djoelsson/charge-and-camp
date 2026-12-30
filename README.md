# Plugs and Pines

Campsite-first discovery for EV road trips: find campgrounds on your route — or
around any place you name — and see every EV charging station near each one.
Live filters, driving distances, printable itinerary, GPX export.

One self-contained HTML file. No build step, no backend, no accounts, no
telemetry.

## Run it

```bash
python3 dev_server.py
# → http://127.0.0.1:8777/index.html
```

Opening `index.html` directly (file://) also works, but some browsers block
localStorage there, so saved trips become session-only.

## What it does

- **Plan a trip** — from → to. Routes via OSRM, finds campgrounds near the
  route, scans for EV chargers near each campground, and reports driving
  distances camp → charger.
- **Browse by place** — name a lake, park, or town plus a radius; same
  discovery centered on a point.
- **Live filters** — campsite type / hookups / cost / reservation, and charger
  network / speed / connector. Places that lack the tag are hidden, and the
  count of hidden places is shown — "unknown" is never treated as "no".
- **Printable itinerary + GPX** — Pro features (see below).
- Free: plan & browse, live filters, driving distances. Pro ($29 once, checkout
  via Polar): save trips (unlimited), GPX export, and printing — plus offline
  bundles and the AFDC data layer when they land.

## Data & attribution

- Routing: OSRM (demo server) · Geocoding: Nominatim
- Campsites & chargers: OpenStreetMap via Overpass — community-mapped, so
  rural coverage is thinner than dealer-grade databases
- © OpenStreetMap contributors, ODbL

## Status

v0.8 prototype. Checkout is wired client-side via Polar.
Live at https://djoelsson.github.io/charge-and-camp/ (GitHub Pages).
See commit history for the build log.