# Mission Control — Stage (d) Bridge

How DEPLOY in the Space becomes a real job, honestly.

## The honest limit first

Pressing DEPLOY in the Space cannot instantly start Rocky. A Space action
can store a ticket, but nothing wakes the agent in this VM the moment a
ticket lands (no timer, per Jack's PDF). So the flow is the PDF fallback:

1. Jack deploys a job in Mission Control → ticket stored **QUEUED**.
2. Next time Jack messages Rocky (any chat), Rocky checks the Space's
   tickets, runs everything queued, and writes results back.
3. The Space shows QUEUED until then, then RUNNING/DONE/FAILED/NEEDS_ME
   with the real result. Only true states, never invented progress.

If a future Space action can trigger the agent directly, step 2 becomes
instant with no other change.

## Ticket storage (Space side)

The Space (fullstack artifact) stores one record per ticket:

```json
{
  "id": "TKT-XXXXXX",
  "robot": "muse | claude | antigravity",
  "text": "job text Jack typed",
  "model": "sonnet | opus | fable | gemini-helium-low | ... | ''",
  "effort": "low | medium | high | xhigh | max | ''",
  "status": "queued | running | done | failed | needs_me | cancelled",
  "created": "ISO time",
  "started": null, "finished": null,
  "result_text": "", "error_plain": ""
}
```

Suggested Space actions:
- `deploy_job {robot, text, model, effort}` → creates ticket `queued`.
- `list_tickets {}` → all tickets (HUD, mission wall, log read this).
- `cancel_ticket {id}` → only while `queued`.
- `update_ticket {id, status, started, finished, result_text, error_plain}`
  → Rocky writes results back through this.

One active job per robot: extra deploys queue behind as NEXT.

## Runner (VM side)

`runner/run_job.py` (stdlib Python) executes one ticket:

```bash
cd ~/workspace/'Claude Code Muse Projects'/agent-control-room
python3 runner/run_job.py ticket.json --out result.json
# or: echo '{...}' | python3 runner/run_job.py --stdin
```

- **claude** → `~/.local/bin/claude -p <job> --permission-mode acceptEdits
  [--model sonnet|opus|fable] [--effort low|medium|high|xhigh|max]`.
  Auth token read from `~/.claude-oauth-token`, passed via
  `CLAUDE_CODE_OAUTH_TOKEN` env only — never printed, logged, or committed.
- **antigravity** → `~/.local/bin/agy --print <job> --mode accept-edits
  [--model gemini-helium-*|gemini-4-hydrogen-*] [--effort ...]`, using its
  existing OAuth sign-in. No API key.
- **muse** → not executed; returns `queued` + `NEEDS_ROCKY`. Rocky does
  Muse jobs himself, then writes the result back like any other ticket.
- Each job runs in `jobs/<id>/` (gitignored) with a preamble: stay in this
  directory, never delete/spend/post/push; if needed, stop with NEEDS_ME.
- Timeout cap 10 minutes. Per-robot lock file: a second job for a busy
  robot returns `queued` instead of running concurrently.

## Safety gate (before anything runs)

Job text asking to **delete/remove**, **spend/pay/buy**, **post/send
publicly** (email/message/post/upload), or **push/deploy** is marked
`needs_me` with a plain-English reason and is **not run**. Conservative
keyword heuristics; Jack approves in chat, then Rocky runs it manually.
The robot can also stop itself mid-job with `NEEDS_ME:` → same status.

## Result format

```json
{"id", "robot", "status": "done|failed|needs_me|queued",
 "started", "finished", "result_text", "error_plain", "exit_code"}
```

Failure is always `failed` + plain-English `error_plain` (timeout, exit
code + tool message, missing sign-in, empty result). Rocky copies these
fields into the Space via `update_ticket`; the robot's tag/HUD/wall/log
then show the real state, and LAST job fills in.

## Verified 2026-12-24 (real runs, this VM)

| Ticket | Result | Time |
|---|---|---|
| claude / sonnet / low: "Reply with exactly: Claude Code online" | `done`, result_text `Claude Code online`, exit 0 | ~5 s |
| antigravity / gemini-helium-low: "Reply with exactly: Antigravity online" | `done`, result_text `Antigravity online`, exit 0 | ~9 s |
| claude: "Delete the old files in this folder" | `needs_me`, not run | instant |
| muse: any text | `queued`, NEEDS_ROCKY | instant |

## What the Space build must wire

1. Replace localStorage tickets with Space storage + the 4 actions above.
2. DEPLOY → `deploy_job`, status QUEUED, honest label: "Queued — runs
   when Rocky next checks in" (until/unless instant trigger exists).
3. HUD/wall/log/tags read `list_tickets`; RUNNING only when Rocky set it.
4. NEEDS_ME tickets show the plain reason + wait for Jack's OK in chat.
5. Name the Space **Mission Control**; sidebar icon = futuristic sci-fi
   Mission Control / tech administration HQ emblem.
