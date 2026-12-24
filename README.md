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

## Stage (b) — the crew: three robots + movement

- MUSE (purple/gold): floating sphere drone, one big glowing eye, slowly
  turning node ring, two articulated tool arms; floats high, bobs, scans.
- CLAUDE CODE (orange): low six-legged crab mech with tripod gait, two
  precise claws, terminal screen face, antennae; scuttles in bursts.
- ANTIGRAVITY (blue-green): manta hover bot, bending two-segment wings,
  thruster glow cone underneath, never touches the floor; glides in wide
  arcs and banks into turns.
- Idle life: A* pathfinding over the deck (never through stations,
  holotable or each other), visiting the holotable, viewport, airlock,
  charging docks and each other's stations, pausing and looking around.
  Holographic name tags show name + current idle activity. No invented
  jobs — real job states arrive in stage (d).
- Press-and-hold a robot to pick it up and carry it; release and it
  settles and returns to its station. Quick tap pulses a highlight ring
  (job panel is stage c). PATROL button flies the camera to each robot
  in turn, then back home.

## Stage (c) — screens, menus, longer ship

- Hull elongated along its axis (z −6.6…+6.6) and the three stations
  staggered along it (MUSE aft, CLAUDE CODE mid, ANTIGRAVITY forward),
  so the crew reads clearly without crowding; roaming space, POIs,
  docks, pathfinding grid and home camera adjusted to match.
- Crew HUD strip: portrait, status light, real current activity,
  next queued job, last job (— until stage d completions). No usage
  numbers (none readable automatically — never invented).
- Tap a robot (or its HUD cell) for its job console: live 3D preview
  of the actual robot model, command-line job input, model picker and
  effort setting only where the real CLI supports them, DEPLOY button.
  Verified 2026-12-24 in the VM: Claude Code `--model` aliases
  sonnet/opus/fable and `--effort` low…max (`claude --help`);
  Antigravity `agy models` lists Gemini Helium/Hydrogen tiers and
  `agy --help` confirms `--effort`. Muse has no verifiable picker,
  so it shows a fixed MUSE — CAPTAIN label.
- DEPLOY creates a local QUEUED ticket (localStorage) only — clearly
  labeled; real execution connects in stage (d). Mission wall and
  station monitors show the real queue; MISSION LOG lists every
  ticket with time/robot/status/text, filters by status and robot,
  cancel for queued tickets. Scrolling shrinks the room pinned at top.

### Stage (c) fix pass (Jack's feedback)

- Ship wider and longer: hull radius 4.3 → 5.4 m, length 13.2 → 16.4 m
  (z −8.2…+8.2), viewport opening widened, deck/ribs/lighting/dressing
  spread to match.
- Central console cluster pushed to the two sides: MUSE port-aft,
  CLAUDE CODE starboard-mid, ANTIGRAVITY port-forward, each angled in
  toward an open centre with a clear sightline to the holotable and
  viewport. Robot homes, POIs, docks, obstacles, bounds and the A*
  grid moved with the new geometry.
- MISSION LOG button toggles the log itself: first press opens it
  (label becomes CLOSE LOG, button stays visible in the pinned room),
  second press on the same button closes it and returns to the room.

### Stage (c) fix pass 2 (Jack's feedback)

- Length approved at 16.4 m and kept; diameter enlarged again: hull
  radius 5.4 → 6.6 m (diameter 10.8 → 13.2 m), centre height 3.3 m,
  viewport/hatch openings, deck, stations (x ±4.95), docks, bounds,
  POIs and the A* grid resized to match.
- More side consoles + LED screen walls: five side console banks
  (NAV, MISSION QUEUE, COMMS, PWR, O2 GEN) with MFDs, switch wings
  and animated Picture-C LED walls, plus four high hull LED segments
  (TELEMETRY, STAR CHART, SYSTEMS, DRIVE). Centre deck stays open.
  The MISSION QUEUE wall reads the real local ticket counts — no
  fake job data. LED redraws are staggered to keep uploads cheap.
- Orbit controls inverted to grab-the-world (iPhone home-screen
  style): drag/swipe left → scene moves right, right → left,
  down → up, up → down. Pinch/scroll zoom, inertia, tap robot,
  hold-to-carry (still follows the pointer), PATROL, RESET and the
  MISSION LOG toggle are unchanged.
