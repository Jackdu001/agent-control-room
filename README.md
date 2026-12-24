# Agent Control Room

A 3D cyberpunk room (Three.js / WebGL) where three AI agents live and work.

## Stage (a) — room, lights, windows

- Dark teal/navy hacker den: three empty workstations with multi-monitor rigs,
  server racks with blinking lights, hanging cables, pipes, bookshelf, posters,
  beat-up sofa, charging station, holographic planning table.
- Front wall: two huge windows with animated rain on the glass; outside, a deep
  neon city with stacked towers, animated abstract billboards and flying traffic.
- One full wall is the LED MISSION WALL (dark standby, no job data yet).
- Back wall: heavy sliding blast door. One cool white tube light, monitor glow,
  neon spill, bloom, haze, fake floor reflections.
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
