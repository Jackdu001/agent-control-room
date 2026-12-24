#!/usr/bin/env python3
"""Mission Control stage (d) job runner.

Takes one ticket JSON and executes it with the robot's real CLI in this VM:
  claude      -> Claude Code CLI (~/.local/bin/claude), headless print mode
  antigravity -> Antigravity CLI (~/.local/bin/agy), print mode, existing sign-in
  muse        -> not executed here; Rocky does Muse jobs himself (NEEDS_ROCKY)

Usage:
  run_job.py ticket.json [--out result.json]
  run_job.py --stdin [--out result.json]

Ticket: {"id": "...", "robot": "muse|claude|antigravity",
         "text": "...", "model": "...", "effort": "..."}

Result (printed as JSON, and written to --out if given):
  {"id", "robot", "status": "done|failed|needs_me|queued",
   "started", "finished", "result_text", "error_plain", "exit_code"}

Safety: jobs asking to delete, spend/pay, post/send publicly, or push/deploy
are marked needs_me and never run. One job at a time per robot (lock file).
Each job runs in jobs/<id>/ inside this repo. Stdlib only.
No token/key is ever printed, logged, or written to the result.
"""
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home()
REPO = Path(__file__).resolve().parent.parent
JOBS_DIR = REPO / "jobs"
LOCK_DIR = REPO / "runner" / ".locks"
TIMEOUT_CAP_S = 600  # 10 minutes
RESULT_CAP = 20000

CLAUDE_BIN = HOME / ".local" / "bin" / "claude"
CLAUDE_TOKEN_FILE = HOME / ".claude-oauth-token"
AGY_BIN = HOME / ".local" / "bin" / "agy"

CLAUDE_MODELS = {"sonnet", "opus", "fable"}
CLAUDE_EFFORTS = {"low", "medium", "high", "xhigh", "max"}
AGY_MODELS = {
    "gemini-helium-high", "gemini-helium-xhigh",
    "gemini-helium-medium", "gemini-helium-low",
    "gemini-4-hydrogen-high", "gemini-4-hydrogen-xhigh",
    "gemini-4-hydrogen-medium", "gemini-4-hydrogen-low",
}
AGY_EFFORTS = {"none", "low", "medium", "high", "xhigh", "max"}

# Conservative NEEDS_ME gate: (pattern, plain reason). Checked before running.
GATE = [
    (r"\b(delete|remove|erase|wipe|destroy|rm\s+-|rmdir|unlink|trash|purge)\b",
     "asks to delete or remove something"),
    (r"\b(pay|spend|buy|purchase|checkout|transfer|send money|wire|invoice|"
     r"subscribe|donate|tip)\b",
     "asks to spend or move money"),
    (r"\b(post|tweet|publish|send (an? )?(email|message|dm|text)|email|"
     r"message|reply to|comment on|share publicly|upload)\b",
     "asks to post or send something publicly"),
    (r"\b(push|deploy|release|merge|force[- ]push|git push)\b",
     "asks to push or deploy"),
]

JOB_PREAMBLE = (
    "You are working a job ticket from Mission Control. Work only inside the "
    "current directory; do not read or modify anything outside it. Never "
    "delete files, spend money, post or send anything publicly, or push/"
    "deploy. If the job needs any of that, stop and reply starting with "
    "NEEDS_ME: plus a one-line reason. Otherwise do the job and reply with "
    "the result.\n\nJOB:\n"
)


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def gate_reason(text):
    low = text.lower()
    for pattern, reason in GATE:
        if re.search(pattern, low):
            return reason
    return None


def acquire_lock(robot):
    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    lock = LOCK_DIR / f"{robot}.lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        # Stale lock (older than timeout cap + slack) may be taken over.
        try:
            age = time.time() - lock.stat().st_mtime
        except OSError:
            age = 0
        if age > TIMEOUT_CAP_S + 120:
            lock.unlink(missing_ok=True)
            return acquire_lock(robot)
        return None
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return lock


def run_cli(cmd, cwd, env, timeout_s):
    try:
        proc = subprocess.run(
            cmd, cwd=cwd, env=env, capture_output=True, text=True,
            timeout=timeout_s,
        )
        return proc.returncode, proc.stdout or "", proc.stderr or "", None
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return None, out, "", f"timed out after {timeout_s} seconds"
    except OSError as e:
        return None, "", "", f"could not start the tool: {e}"


def execute(ticket):
    tid = str(ticket.get("id") or "unknown")
    robot = str(ticket.get("robot") or "").lower()
    text = str(ticket.get("text") or "").strip()
    model = str(ticket.get("model") or "").strip()
    effort = str(ticket.get("effort") or "").strip()
    result = {
        "id": tid, "robot": robot, "status": "failed",
        "started": now_iso(), "finished": None,
        "result_text": "", "error_plain": "", "exit_code": None,
    }

    def finish(status, result_text="", error_plain="", exit_code=None):
        result.update(status=status, finished=now_iso(),
                      result_text=result_text[:RESULT_CAP],
                      error_plain=error_plain, exit_code=exit_code)
        return result

    if robot not in ("muse", "claude", "antigravity"):
        return finish("failed", error_plain=f"unknown robot: {robot or '(empty)'}")
    if not text:
        return finish("failed", error_plain="job text is empty")

    if robot == "muse":
        return finish(
            "queued",
            result_text="NEEDS_ROCKY: Muse jobs are done by Rocky himself; "
                        "ticket stays queued until he picks it up.")

    reason = gate_reason(text)
    if reason:
        return finish(
            "needs_me",
            error_plain=f"not run: this job {reason}. Jack must approve it first.")

    # Validate model/effort against what the CLIs really offer.
    if robot == "claude":
        if model and model not in CLAUDE_MODELS:
            return finish("failed", error_plain=f"Claude Code model not offered: {model}")
        if effort and effort not in CLAUDE_EFFORTS:
            return finish("failed", error_plain=f"Claude Code effort not offered: {effort}")
    else:
        if model and model not in AGY_MODELS:
            return finish("failed", error_plain=f"Antigravity model not offered: {model}")
        if effort and effort not in AGY_EFFORTS:
            return finish("failed", error_plain=f"Antigravity effort not offered: {effort}")

    lock = acquire_lock(robot)
    if lock is None:
        return finish("queued",
                      result_text=f"{robot} is already running a job; "
                                  "this ticket waits its turn.")
    try:
        safe_id = re.sub(r"[^A-Za-z0-9_.-]", "_", tid)[:80] or "job"
        workdir = JOBS_DIR / safe_id
        workdir.mkdir(parents=True, exist_ok=True)
        timeout_s = min(int(ticket.get("timeout_s") or TIMEOUT_CAP_S), TIMEOUT_CAP_S)
        prompt = JOB_PREAMBLE + text
        env = dict(os.environ)

        if robot == "claude":
            if not CLAUDE_BIN.exists():
                return finish("failed", error_plain="Claude Code CLI not found in this VM")
            try:
                token = CLAUDE_TOKEN_FILE.read_text().strip()
            except OSError:
                return finish("failed", error_plain="Claude Code sign-in token file missing")
            env["CLAUDE_CODE_OAUTH_TOKEN"] = token  # env only, never logged
            cmd = [str(CLAUDE_BIN), "-p", prompt,
                   "--permission-mode", "acceptEdits"]
            if model:
                cmd += ["--model", model]
            if effort:
                cmd += ["--effort", effort]
        else:
            if not AGY_BIN.exists():
                return finish("failed", error_plain="Antigravity CLI not found in this VM")
            cmd = [str(AGY_BIN), "--print", prompt, "--mode", "accept-edits",
                   "--print-timeout", f"{timeout_s}s"]
            if model:
                cmd += ["--model", model]
            if effort:
                cmd += ["--effort", effort]

        code, out, err, run_err = run_cli(cmd, workdir, env, timeout_s)
        out = out.strip()
        if run_err:
            return finish("failed", result_text=out,
                          error_plain=f"job {run_err}", exit_code=code)
        if out.startswith("NEEDS_ME:"):
            return finish("needs_me", result_text=out,
                          error_plain="the robot stopped and asked for Jack: "
                                      + out.split(":", 1)[1].strip()[:300],
                          exit_code=code)
        if code != 0:
            detail = (err.strip() or out)[-500:]
            return finish("failed", result_text=out,
                          error_plain=f"tool exited with code {code}. {detail}",
                          exit_code=code)
        if not out:
            return finish("failed",
                          error_plain="tool finished but returned no result text",
                          exit_code=code)
        return finish("done", result_text=out, exit_code=code)
    finally:
        lock.unlink(missing_ok=True)


def main(argv):
    args = [a for a in argv[1:] if a != "--stdin"]
    use_stdin = "--stdin" in argv
    out_path = None
    if "--out" in args:
        i = args.index("--out")
        out_path = args[i + 1]
        args = args[:i] + args[i + 2:]
    if use_stdin:
        ticket = json.load(sys.stdin)
    elif args:
        ticket = json.loads(Path(args[0]).read_text())
    else:
        print(__doc__)
        return 2
    result = execute(ticket)
    payload = json.dumps(result, indent=2)
    if out_path:
        Path(out_path).write_text(payload + "\n")
    print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
