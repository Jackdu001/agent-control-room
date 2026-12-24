# Mission Control (Agent Control Room)

A 3D spaceship control room (Three.js / WebGL) where three AI agents live,
roam, and take real jobs. Built in five stages from Jack's spec PDF; **all
stages (a)–(e) complete and approved by Jack on Dec 24, 2026.**

Live app: **Mission Control** Space (slug `mission-control`, satellite-emblem
sidebar logo), private to Jack. This repo holds the standalone Three.js scene
(`index.html`), the job runner (`runner/run_job.py`), and the bridge doc
(`docs/STAGE-D-BRIDGE.md`). No keys, tokens, or sign-in files are in this repo
or the page — ever.

## The ship

Cylindrical pressure-hull cockpit (original design inspired by the Project
Hail Mary film ship language — no copied logos, text, or characters):

- **16.4 m diameter × 16.4 m length** hull: curved walls wrapping into a
  curved ceiling, segmented hull rings/ribs with bolts, longitudinal
  stringers, deck-plate floor with grates and guide strips. Hull sectors
  blocking the camera fade out.
- Three cockpit stations integrated into the hull sides (MUSE port-aft,
  CLAUDE CODE starboard-mid, ANTIGRAVITY port-forward, angled inward):
  captain seats with orange harness straps, overhead switch panels densely
  packed with ~1,500 instanced amber/green/accent backlit buttons, toggles
  and indicators, small chunky MFD screens with physical bezel buttons and
  knobs, joysticks.
- Side console banks with animated LED walls (NAV, MISSION QUEUE, COMMS,
  PWR, O2 GEN) plus high hull LED segments (TELEMETRY, STAR CHART, SYSTEMS,
  DRIVE). The centre deck stays open with a clear sightline to the holotable
  and the large circular forward viewport. The MISSION QUEUE wall reads real
  ticket counts — no fake job data.
- Circular aft hatch/airlock with concentric ridged rings and orange accent,
  round portholes, quilted padded hull panels, exposed colorful wiring,
  stowage pouches, handrails, ladder, holotable, curved mission wall.
- Colors: near-black `#05090B`, dark teal `#0B2A2E`, monitor green
  `#35F2A0`, orange `#FF8A1F`, purple `#9A1FFF`; warm amber practicals vs
  teal-green shadows, ACES tone mapping, restrained bloom, soft shadows,
  CC0 Poly Haven PBR textures (see CREDITS.md). Procedural geometry — detailed,
  not photoreal.

## Living seeded space

The galaxy outside is procedural and seeded by the current hour
(`?seed=N` overrides): revisiting later shows a different star system —
different starfield, three original constellations, nebula colors/positions,
galaxy placement/tilt, planet colors/position/ring tilt, moon position.
While open it evolves: twinkling parallax stars, planet moves and rotates,
galaxy and nebulas drift, passing ships, asteroids, shooting stars. Travelling
through changing space, not a static backdrop.

## The crew — three robots

Exactly three, distinct by shape, none humanoid, same look in room, HUD, and
job panel. They start assembled in the open centre facing you, then disperse
to their stations and roam.

1. **MUSE** (captain, purple/gold): floating sphere drone, one big glowing
   gold eye tracking side to side, slowly turning node ring, two articulated
   tool arms, antenna, thruster halo. Floats high (~1.9 m), bobs, scans.
2. **CLAUDE CODE** (orange): low six-legged crab mech, real tripod gait, two
   pinching claws, terminal screen face, antennae, sensor dome. Scuttles in
   bursts.
3. **ANTIGRAVITY** (blue-green): manta hover bot, two-segment bending/flapping
   wings, glowing eyes, dorsal/tail fins, thruster cone/halo, never touches
   the floor. Glides wide arcs, banks into turns.

Movement: A* pathfinding + steering/separation around stations, holotable,
ladder, and each other, with stuck-detection/repathing. Idle loop visits the
holotable, viewport ("Watching the stars"), airlock, charging docks, each
other's stations, and home — pause, face, scan, move on. Holographic name
tags always face the camera: name + real current activity only. **Never
invented work** — during real jobs they show the real job/step; idle, they
show room activity. Press-and-hold ~220 ms picks a robot up ("Being
carried"); release and it settles and pathfinds back. Quick tap opens its
job panel.

## Screens and menus

All Picture-C style: near-black glass, faint teal grid, sharp angled
orange/purple frames, orange corner stripes, thin technical lettering,
glitch-in. All English.

- **Crew HUD** slim see-through strip: portrait, status light, real current
  activity, last job, next job. No usage numbers — none are readable
  automatically, so none are invented and Jack is never asked to type one.
- **Job panel** (tap robot or HUD cell): live 3D preview of the actual robot
  model, command-line job input, model picker, effort where supported,
  DEPLOY, result area. Bottom sheet on phone.
- **Model/effort pickers** verified Dec 24, 2026 in the VM (no inference run
  to list them): Claude Code `--model` sonnet (default)/opus/fable,
  `--effort` low/medium/high/xhigh/max. Antigravity `agy models`:
  gemini-helium-{high,xhigh,medium,low},
  gemini-4-hydrogen-{high,xhigh,medium,low}; `--effort`
  none/low/medium/high/xhigh/max. Muse has no verifiable picker, so it shows
  a fixed "MUSE — CAPTAIN" label — no fake options.
- **Mission wall + station monitors** show the real ticket queue; empty
  state reads "NO ACTIVE JOBS."
- **MISSION LOG**: every ticket's time/robot/status/full text/result, filter
  by status and robot, cancel queued; scrolling shrinks the room pinned at
  top. The button toggles itself: press MISSION LOG to open (it reads CLOSE
  LOG and stays visible), press again to close.

## Real job connections — the DEPLOY bridge

DEPLOY in Mission Control queues a ticket; it does not instantly start
anything. Rocky checks the queue when Jack messages, picks the ticket up,
and writes the result back into the ship:

- **CLAUDE CODE** tickets → Rocky runs the Claude Code CLI in his VM
  (`runner/run_job.py` → `claude -p … --permission-mode acceptEdits`, optional
  `--model` / `--effort`).
- **ANTIGRAVITY** tickets → Rocky runs the Antigravity CLI in his VM
  (`agy --print … --mode accept-edits`, optional `--model` / `--effort`),
  using the existing sign-in — no paid API key.
- **MUSE** tickets → Rocky does the job himself.

Ticket statuses are only true states: queued / running / done / failed /
needs_me / cancelled. Failure shows FAILED with a plain-English reason.
HUD, mission wall, name tags, panels, and log all read real ticket states.
Runner details: sandbox `jobs/<id>/` (gitignored), stay-in-directory /
never-delete-spend-post-push preamble, 10-minute timeout, one job at a time
per robot, model/effort allowlist. See `docs/STAGE-D-BRIDGE.md`.

**NEEDS ME gate:** jobs that ask to delete/remove, spend/pay/buy, post/send
publicly, or push/deploy are held as `needs_me` with a plain reason and never
run until Jack approves. A robot can also self-stop with `NEEDS_ME:`.

Verified end to end Dec 24, 2026: Muse, Claude Code (sonnet/low), and
Antigravity (gemini-helium-low) test tickets all completed through the app
and landed DONE in the mission log.

## Controls

- Drag to orbit 360°, tilt, pinch/scroll zoom, inertia, camera never goes
  through the floor. RESET VIEW and PATROL (flies to each robot) buttons.
- **Horizontal is inverted / grab-the-world** (Jack's preference): swipe left
  = look right, swipe right = look left.
- **Vertical is direct**: finger moves up = look up, finger moves down =
  look down.
- Robot hold-drag follows the pointer normally.

## Phone speed — adaptive quality

Adaptive HIGH/MED/LOW/MIN quality scaler driven by measured frame rate:
phone starts MED and ramps to HIGH if frames are clean, steps down fast if
slow (pixel ratio, bloom, shadows, LED-wall redraw rate, star/particle
counts), steps back up only after sustained headroom. Static cockpit
geometry is merged by material to cut draw calls; the job-panel preview
WebGL context is created lazily; HUD updates only on change; render loop and
ticket polling **pause when the page is hidden** and resume cleanly. A
Picture-C loading screen paints first. A small bottom-left chip shows
`QUALITY AUTO · tier · measured FPS` with real numbers only.

## Stages

- **(a) Room** — cylindrical cockpit, lights, viewport, living galaxy.
  Approved Dec 24, 2026 ("beautiful").
- **(b) Robots** — three robots, movement, name tags, carry-drag, PATROL.
  Approved Dec 24, 2026.
- **(c) Screens/menus** — HUD, job panels, model pickers, mission wall/log,
  side consoles/LED walls, wider hull, inverted horizontal drag.
  Approved Dec 24, 2026.
- **(d) Real job connections** — ticket DEPLOY bridge, VM runner for Claude
  Code + Antigravity CLIs, NEEDS ME gate, vertical drag flip, diameter
  enlarged to 16.4 m. Approved Dec 24, 2026.
- **(e) Phone speed** — adaptive quality scaler, FPS chip, pause when
  hidden, faster first paint. Approved Dec 24, 2026 — **Mission Control
  complete.**

## Run the standalone scene

Serve the folder over HTTP and open `index.html`, e.g.:

```sh
python3 -m http.server 8734
# open http://localhost:8734/
```

Three.js 0.160.0 loads from the jsDelivr CDN via importmap.
Views for screenshots: `?view=home|back|console|window`, `?seed=N` for the
galaxy seed.

## Credits

CC0 Poly Haven PBR textures — see CREDITS.md. All other art is original and
procedural. Three.js is MIT-licensed, loaded from CDN.

## Authors

Mission Control was built by Jack (Jackdu001) with Muse (Rocky) — Rocky
and his subagents wrote the code. The Claude Code and Antigravity CLIs are
runtime job executors: they were tested through DEPLOY tickets to prove the
bridge works, but they did not author this project's code.
