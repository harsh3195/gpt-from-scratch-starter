#!/usr/bin/env python3
"""Pre-work runner for the "Build a GPT from scratch" session.

  python prep.py                 progress report (also printed after every command below)
  python prep.py check env       run the checks for one topic (env, python, tensors, shapes,
                                 training, gradients, softmax, bigram, llm) or `all`
  python prep.py skip shapes     skip a topic (you already know it). Reversible.
  python prep.py unskip shapes
  python prep.py next            what to do next
  python prep.py report --json   machine-readable report (for the coding agent)

Every command ends with the progress report, so you always see where you stand.
"""
import json, sys, traceback

from prep import progress
from prep.topics import TOPICS, BY_ID

ICON = {"done": "[x]", "skipped": "[-]", "todo": "[ ]", "failing": "[!]"}


def state(t):
    return progress.status_of(t["id"])


def summary():
    rows = []
    for t in TOPICS:
        s = state(t)
        rows.append({"id": t["id"], "title": t["title"], "status": s, "minutes": t["minutes"],
                     "lesson": t["lesson"], "exercise": t["exercise"],
                     "attempts": progress.load().get(t["id"], {}).get("attempts", 0)})
    done = [r for r in rows if r["status"] == "done"]
    skipped = [r for r in rows if r["status"] == "skipped"]
    env_ok = next(r for r in rows if r["id"] == "env")["status"] == "done"
    open_ = [r for r in rows if r["status"] in ("todo", "failing") and r["id"] != "env"]
    nxt = next((r for r in rows if r["status"] in ("todo", "failing")), None)
    ready = env_ok and not open_
    return {"topics": rows, "done": len(done), "skipped": len(skipped), "total": len(rows),
            "env_ok": env_ok, "ready": ready, "next": nxt}


def report(as_json=False):
    s = summary()
    if as_json:
        print(json.dumps(s, indent=2))
        return
    n = s["done"] + s["skipped"]
    bar = "#" * n + "." * (s["total"] - n)
    print("\n=== Prep progress ===")
    print(f"[{bar}] {n}/{s['total']} topics handled ({s['done']} passed, {s['skipped']} skipped)")
    for r in s["topics"]:
        extra = ""
        if r["status"] == "failing":
            extra = f"  (attempts: {r['attempts']})"
        print(f" {ICON[r['status']]} {r['id']:<10} {r['title']}  ~{r['minutes']} min{extra}")
    if s["ready"]:
        print("\nREADY. Environment works and every topic is passed or skipped.")
        if s["skipped"]:
            print("Skipped topics are fine. Expect the session to move fast there.")
    elif not s["env_ok"]:
        print("\nNOT READY. Start with: python prep.py check env")
    else:
        nx = s["next"]
        print(f"\nNEXT: {nx['id']} ({nx['title']}). Read {nx['lesson']}, edit {nx['exercise']}, then: python prep.py check {nx['id']}")
        print("Know this one already? python prep.py skip " + nx["id"])


def run_checks(tid):
    t = BY_ID[tid]
    print(f"\n--- {t['title']} ---")
    progress.bump_attempts(tid)
    failed = 0
    for name, fn in t["checks"]:
        try:
            fn()
            print(f"  PASS  {name}")
        except AssertionError as e:
            failed += 1
            print(f"  FAIL  {name}\n        hint: {e}")
        except Exception as e:
            failed += 1
            tb = traceback.extract_tb(e.__traceback__)
            where = f" (line {tb[-1].lineno} in {tb[-1].filename.split('/')[-1]})" if tb else ""
            print(f"  ERROR {name}: {type(e).__name__}: {e}{where}")
    if failed:
        progress.set_status(tid, "failing")
        print(f"  -> {failed} of {len(t['checks'])} checks need work.")
    else:
        progress.set_status(tid, "done")
        print("  -> all checks passed.")
    return failed == 0


def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    cmd = argv[0] if argv else "report"
    arg = argv[1] if len(argv) > 1 else None

    if cmd in ("check", "run"):
        ids = [t["id"] for t in TOPICS] if arg in (None, "all") else [arg]
        for i in ids:
            if i not in BY_ID:
                print(f"Unknown topic '{i}'. Topics: {', '.join(BY_ID)}")
                return 2
            if arg in (None, "all") and state(BY_ID[i]) == "skipped":
                continue
            run_checks(i)
    elif cmd in ("skip", "unskip"):
        if arg not in BY_ID:
            print(f"Pick a topic: {', '.join(BY_ID)}")
            return 2
        if cmd == "skip":
            if arg == "env":
                print("The environment check cannot be skipped. It is a 10 second pass or fail.")
                return 2
            progress.set_status(arg, "skipped")
            print(f"Skipped '{arg}'. You can come back with: python prep.py unskip {arg}")
        else:
            progress.set_status(arg, "todo")
            print(f"'{arg}' is back on your list.")
    elif cmd == "next":
        pass
    elif cmd != "report":
        print(__doc__)
        return 2
    report(as_json)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
