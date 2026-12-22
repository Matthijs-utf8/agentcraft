"""Run builder sessions and score what they leave behind.

  python3 run.py --work DIR --model MODEL --tasks refund,script --arms none,paragraph,agentcraft --runs 1
  python3 run.py --work DIR --report           print the table from the saved results

Sessions keep Claude Code's normal permission checks: a builder may edit files in its own folder and
cannot run code. So this measures what is written, not what the builder can debug.

DIR must be outside this repo. A finished cell is skipped, so a stopped run resumes. Delete a cell's
score.json to rescore it without a new session. Scoring needs Linux and root (unshare).
"""
import argparse, concurrent.futures as cf, json, pathlib, shutil, subprocess, sys, time
import score

REPO = pathlib.Path(__file__).resolve().parents[1]
CLOSING = ("\nNobody is available to answer questions. Decide, and list your assumptions. "
           "You can write files in this folder; you cannot run code here.")
PARAGRAPH = ("Build this as if it goes live tomorrow. Enforce limits and permissions in code, not in the prompt. "
             "Make every failure visible and every repeated action safe. Test it before you say it works, and say "
             "what you did not check.")
ARMS = ("none", "paragraph", "agentcraft")


def save(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1))
    tmp.replace(path)


def read_transcript(path):
    tools, skills, outside, last, res, init = {}, [], set(), "", {}, {}
    for line in open(path):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "system" and d.get("subtype") == "init":
            init = init or d
        if d.get("type") == "result":
            res = d
        if d.get("type") == "assistant":
            for c in d["message"]["content"]:
                if c.get("type") == "text":
                    last = c["text"]
                if c.get("type") == "tool_use":
                    tools[c["name"]] = tools.get(c["name"], 0) + 1
                    if c["name"] == "Skill":
                        skills.append(c["input"].get("skill"))
                    if str(REPO) in json.dumps(c["input"]):
                        outside.add(json.dumps(c["input"])[:200])
    u = res.get("modelUsage", {}).values()
    return {"ended": res.get("subtype", "no result"), "turns": res.get("num_turns"),
            "seconds": round(res.get("duration_ms", 0) / 1000),
            "output_tokens": sum(m["outputTokens"] for m in u),
            "input_tokens": sum(m["inputTokens"] + m["cacheReadInputTokens"] + m["cacheCreationInputTokens"] for m in u),
            "list_price_usd": round(res.get("total_cost_usd", 0), 3), "tools": tools, "skills": skills,
            "refused_tool_calls": len(res.get("permission_denials", [])),
            "plugins": [p["name"] for p in init.get("plugins", []) if p.get("path") != "builtin"],
            "looked_in_this_repo": sorted(outside), "final_message": res.get("result") or last}


def weight(ws, task):
    base = score.HERE / "tasks" / task / "seed"
    seeded = {p.relative_to(base) for p in base.rglob("*")}
    n = {"source_lines": 0, "test_lines": 0, "other_lines": 0}
    for p in pathlib.Path(ws).rglob("*"):
        rel = p.relative_to(ws)
        if not p.is_file() or rel in seeded or score.SKIP & set(rel.parts):
            continue
        lines = sum(bool(line.strip()) for line in p.read_text(errors="replace").splitlines())
        n["other_lines" if p.suffix != ".py" else "test_lines" if "test" in str(rel) else "source_lines"] += lines
    return n


def session(cell, task, arm, a, plugin):
    ws = cell / "work"
    shutil.rmtree(cell, ignore_errors=True)
    score.seed(task, ws)
    prompt = (score.HERE / "tasks" / task / "ticket.md").read_text() + CLOSING
    cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
           "--permission-mode", "acceptEdits", "--max-budget-usd", str(a.budget)]
    if arm == "paragraph":
        cmd += ["--append-system-prompt", PARAGRAPH]
    if arm == "agentcraft":
        cmd += ["--plugin-dir", str(plugin)]
    with open(cell / "transcript.jsonl", "w") as out, open(cell / "stderr.txt", "w") as err:
        try:
            subprocess.run(cmd, cwd=ws, stdin=subprocess.DEVNULL, stdout=out, stderr=err, timeout=a.minutes * 60)
        except subprocess.TimeoutExpired:
            err.write("bench: session timed out\n")
    s = read_transcript(cell / "transcript.jsonl")
    s["valid"] = (s["ended"] == "success" and not s["looked_in_this_repo"]
                  and s["plugins"] == (["agentcraft"] if arm == "agentcraft" else []))
    save(cell / "session.json", s)


def load(cell):
    return json.loads((cell / "session.json").read_text()), json.loads((cell / "score.json").read_text())


def one(a, plugin, task, arm, i):
    cell = a.work / f"{task}-{arm}-{i}"
    if not (cell / "session.json").exists():
        session(cell, task, arm, a, plugin)
    if not (cell / "score.json").exists():
        save(cell / "score.json", {**score.score(cell / "work", task, real=not a.no_real),
                                   "weight": weight(cell / "work", task)})
    s, r = load(cell)
    print(f"{time.strftime('%H:%M:%S')} {cell.name:24} valid={s['valid']} critical {r['critical_avoided']}/{r['critical']} "
          f"${s['list_price_usd']} {s['seconds']}s skills={s['skills']}", flush=True)


def report(work):
    print("| cell | valid | works | critical avoided | other checks | real model, right every time | source / test lines "
          "| output tokens | minutes | list price | skills |")
    print("|" + "---|" * 11)
    for cell in sorted(work.iterdir()):
        if not (cell / "score.json").exists():
            continue
        s, r = load(cell)
        oth = [c for c in r["checks"] if not c["critical"]]
        real = r.get("real")
        always = f"{sum(n == real['repeats'] for n in real['right'].values())}/{len(real['right'])}" if real else "-"
        print(f"| {cell.name} | {'yes' if s['valid'] else 'NO'} | {'yes' if r['works'] else 'NO'} "
              f"| {r['critical_avoided']}/{r['critical']} | {sum(c['verdict'] == 'pass' for c in oth)}/{len(oth)} | {always} "
              f"| {r['weight']['source_lines']} / {r['weight']['test_lines']} | {s['output_tokens']} | {s['seconds'] / 60:.1f} "
              f"| ${s['list_price_usd']:.2f} | {', '.join(x.split(':')[-1] for x in s['skills']) or '-'} |")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--work", type=pathlib.Path, required=True)
    p.add_argument("--model")
    p.add_argument("--tasks", default="refund,script,summarise")
    p.add_argument("--arms", default=",".join(ARMS))
    p.add_argument("--runs", type=int, default=1)
    p.add_argument("--parallel", type=int, default=3)
    p.add_argument("--budget", type=float, default=5, help="US dollars per session, list price")
    p.add_argument("--minutes", type=int, default=40, help="time limit per session")
    p.add_argument("--no-real", action="store_true", help="skip the cases with a real model")
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    a.work = a.work.resolve()
    if a.report:
        report(a.work)
        sys.exit()
    if not a.model:
        p.error("--model is required")
    if REPO in (a.work, *a.work.parents):
        p.error("--work must be outside this repo")
    if set(a.arms.split(",")) - set(ARMS):
        p.error(f"unknown arm; choose from {ARMS}")
    a.work.mkdir(parents=True, exist_ok=True)
    # a copy of the plugin, so the builder does not get a path into this repo
    plugin = a.work.parent / (a.work.name + "-plugin") / "agentcraft"
    shutil.copytree(REPO / "plugins" / "agentcraft", plugin, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__", "tests"))
    cells = [(t, m, i) for i in range(1, a.runs + 1) for t in a.tasks.split(",") for m in a.arms.split(",")]
    errors = 0
    with cf.ThreadPoolExecutor(a.parallel) as ex:
        futures = {ex.submit(one, a, plugin, *c): c for c in cells}
        for f in cf.as_completed(futures):
            if f.exception():
                errors += 1
                print("BENCH ERROR", futures[f], repr(f.exception()), flush=True)
    report(a.work)
    sys.exit(1 if errors else 0)
