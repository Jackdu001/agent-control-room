# Agent Control Room

A 3D cyberpunk spaceship control room (Three.js / WebGL) where three AI agents live and work.

## Stage (a) — cylindrical pressure-hull cockpit

Rebuilt as a cylindrical spacecraft cockpit (original design inspired by the
Project Hail Mary film ship language — no copied logos, text or characters):

- True cylindrical pressure hull: curved walls wrapping into a curved ceiling,
  segmented hull rings/ribs with bolts, longitudinal stringers, deck plate
  insert with curved edges, grates, tie-down rings and guide strips. No flat
  apartment walls or rectangular room corners. Hull sectors and bulkheads
  blocking the camera fade out.
- Three cockpit stations integrated into the hull (MUSE purple, CLAUDE CODE
  orange, ANTIGRAVITY blue-green): captain seats with orange harness straps,
  overhead and side switch panels densely packed with hundreds of instanced
  amber/green/accent backlit buttons, toggles and indicator blocks, small
  chunky MFD screens with physical bezel buttons and knobs, side consoles,
  joysticks.
- Circular aft hatch/airlock with concentric ridged rings, orange accent ring,
  wheel and star porthole; large forward viewport plus round hull portholes.
- Mission wall as a curved hull display segment; quilted padded fabric hull
  panels; exposed colorful wiring bundles and iridescent equipment bays;
  stowage pouches, labeled equipment modules, handrails, ladder, holotable.
- Warm amber practical light vs teal-green shadow, circadian ceiling strips,
  nebula spill through the viewport, CC0 PBR textures (see CREDITS.md), ACES
  tone mapping, soft shadows, restrained bloom, phone auto-quality scaling.

## Living seeded space

The space outside is procedural and seeded by the current hour
(`?seed=N` overrides): revisiting later shows a different star system —
different starfield, constellations (connected star patterns), nebula
colors/positions, galaxy placement, planet colors/position/ring tilt, moon.
While open it evolves: stars twinkle and parallax-drift, the planet slowly
moves and rotates, the galaxy drifts, nebulas shimmer, ships pass, and
shooting stars appear occasionally. It should feel like travelling through
changing space, not a static backdrop.

No robots yet (stage b), no menus/HUD/job panels yet (stage c).

## Run

Serve the folder over HTTP and open `index.html`, e.g.:

```sh
python3 -m http.server 8734
# open http://localhost:8734/
```

Three.js 0.160.0 loads from the jsDelivr CDN via importmap.
Camera: drag to orbit, scroll/pinch zoom, RESET VIEW button.
Views for screenshots: `?view=home|back|console|window`.
