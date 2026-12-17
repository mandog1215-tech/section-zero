# Section Zero Interactive — the studio site

The public home of Section Zero Interactive, an independent game studio.

**Live site:** https://mandog1215-tech.github.io/section-zero/

## What the site shows

| Page | File | What it covers |
|---|---|---|
| Home | `index.html` | the studio in one line, Formation Lap as the main focus, every game |
| Formation Lap | `projects/formation-lap/` | the racing-series promoter simulation, in active development |
| AirportSim | `projects/airportsim/` (4 pages) | overview, the airlines, the living world, screenshots; paused at a recorded resume point |
| WorldForge | `projects/worldforge/` | the world simulation; archived at a completed checkpoint |
| Blacksite | `projects/blacksite/` | the physics sandbox; archived at a recorded checkpoint |
| Roadmap | `development/` | Formation Lap's road to 1.0, stage by stage |
| Studio | `studio.html` | who the studio is and what it stands for |

## How the site is built

Every page is written once in `_source/pages/`. A small script wraps
each one in the same header, navigation, sub-navigation and footer:

```
python3 _source/build.py
```

It writes the HTML files GitHub Pages serves. Never edit the built HTML
by hand: change the source page, then run the build.

- Each source page starts with a settings block (`path`, `title`,
  `description`, `nav`, optional `subnav` and `fine`), followed by its
  body.
- `{{root}}` in a page becomes the relative path back to the site root.
- `{{circuits}}` becomes the Formation Lap circuit sheet, drawn from
  `_source/circuits.json` (the game's own circuit data).
- The navigation, the AirportSim sub-navigation and the footer are
  defined once, in `_source/build.py`.
- Jekyll ignores folders that start with an underscore, so nothing in
  `_source/` is published.
- `style.css` is the whole design system: one typeface (Inter), ink on
  white, warm grey panels, studio gold for what matters. The build
  stamps a version on the stylesheet link; bump it in `build.py` when
  the CSS changes.

Images live with the game they belong to, in `projects/<game>/img/`.
They are real captures from the games or drawn from the games' own
data. None is generated or stock.

## Content rules

- **Formation Lap is the main focus.** The other games are shown as
  they stand (paused or archived), with their record kept.
- **Statuses must be accurate.** No public downloads exist and no
  release dates are announced. Formation Lap's 1.0 ships when Andrew
  says so, after he plays the final build.
- **Numbers are verified** from the games themselves.
- **No real venue names for Formation Lap.** Every circuit carries an
  invented name. The geometry's data licence is credited in the page
  footer.
- **Wording is official and professional.** No mentions of AI and no
  details of how the studio operates internally.
- The site changes only for a real reason: a landing that changes a
  status, a release, or something Andrew asks for.

## Publishing

GitHub Pages serves branch `main`, path `/`. Every push to `main`
republishes the site; there is no other release step. Publishing is
Andrew's call.

## History

- **2026-11-30:** redesigned in charcoal and gold, AirportSim only.
- **2026-12-15:** one simple navigation everywhere; statuses brought
  current.
- **2026-12-16:** overhauled.
  - A light, quiet design.
  - Formation Lap leads.
  - Every page comes from one source and one build, so the header,
    navigation and footer can't drift apart.
  - The old AirportSim, WorldForge and Blacksite pages were rebuilt on
    the new design with their content kept.
