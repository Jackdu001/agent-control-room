# Agent Control Room

A 3D cyberpunk spaceship control room (Three.js / WebGL) where three AI agents live and work.

## Stage (a) — room, lights, windows

- Dark teal/navy ship interior: three empty workstations with multi-monitor rigs,
  computer-core racks with blinking lights, hanging cables, pipes, bookshelf,
  star-chart posters, beat-up sofa (crew lounge), charging/docking bay,
  holographic planning table, storage lockers, wall control panels, glowing
  floor guide strips, AIRLOCK / DECK 07 signage.
- Front wall: two armored viewports with chamfered frames, accent light strips,
  hazard-striped sills and edge-frosted glass, plus round portholes. Outside:
  deep space — layered starfield, Milky Way band, purple/teal/orange nebulas,
  a large spiral galaxy, a ringed planet, a moon, a rotating station, passing
  ships with engine trails, drifting asteroids, occasional shooting stars.
- One full wall is the LED MISSION WALL (dark standby, no job data yet).
- Back wall: airlock blast door with wheel and status lights. Cool white tube
  light, monitor glow, nebula light spill, bloom, haze, wet floor reflections.
- Camera: drag to orbit 360 degrees with inertia, tilt, scroll/pinch zoom,
  floor clamp, RESET VIEW button, walls blocking the view fade out.

No robots yet (stage b), no menus/HUD/job panels yet (stage c).

## Run

Serve the folder over HTTP and open `index.html`, e.g.:

```sh
python3 -m http.server 8734
# open http://localhost:8734/
```

Three.js 0.160.0 loads from the jsDelivr CDN via importmap.
