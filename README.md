# Agent Control Room

A 3D cyberpunk spaceship control room (Three.js / WebGL) where three AI agents live and work.

## Stage (a) — ship interior, lights, viewports

Redesigned as an engineered, lived-in spacecraft interior (functional ship
design language, original design — no office/apartment furniture):

- Pressure-hull architecture: structural ribs and beams, angled lower hull
  panels, segmented wall panels with rivets and conduits, recessed ceiling
  light strips, ducting and cable trays.
- Three hull-integrated console pods (MUSE purple, CLAUDE CODE orange,
  ANTIGRAVITY blue-green): wraparound curved display arrays, angled touch
  glass, physical switch banks, dials, joysticks, equipment-bay doors, and
  acceleration-style seats on floor rails with harness, armrest controls and
  footrest bars (Antigravity gets a docking cradle instead of a seat).
- Ship systems instead of furniture: stowage locker bank (EVA gear, spares,
  med kit), tool wall with workbench and vise, galley nook, drive-spare
  module rack, secured stowage crates with tie-down straps, zero-g handholds,
  computer-core racks, docking/charging bay, holographic planning table,
  LED MISSION WALL (dark standby, no job data yet), airlock blast door.
- Two armored viewports onto darker, high-contrast deep space: layered
  starfield, Milky Way band, nebulas, spiral galaxy, ringed planet, moon,
  rotating station, passing ships, asteroids, shooting stars.
- Desaturated teal-grey hull palette with restrained neon accents, CC0 PBR
  textures (see CREDITS.md), ACES tone mapping, soft shadows, restrained
  bloom, wet floor reflections, phone auto-quality scaling.
- Camera: drag to orbit 360 degrees with inertia, tilt, scroll/pinch zoom,
  floor clamp, RESET VIEW button, walls/ribs blocking the view fade out.

No robots yet (stage b), no menus/HUD/job panels yet (stage c).

## Run

Serve the folder over HTTP and open `index.html`, e.g.:

```sh
python3 -m http.server 8734
# open http://localhost:8734/
```

Three.js 0.160.0 loads from the jsDelivr CDN via importmap.
