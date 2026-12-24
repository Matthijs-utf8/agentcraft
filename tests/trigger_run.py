"""Run the prompts in triggers.md and report which skill loads.

  python3 tests/trigger_run.py --selftest
  python3 tests/trigger_run.py --work DIR --model MODEL [--only build/1,release] [--runs 2] [--save]

--general runs the general prompts in another folder that holds main/ and branch/.

DIR holds the transcripts and must be outside this repo. A finished session is reused, unless the prompt, the repo it
runs in, the plugin or a setting changed. Sessions that did not run are tried again on the next call.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPOS = {"agent": HERE / "fixtures" / "colleague-agent", "general": HERE / "fixtures" / "orderdesk"}
USER_ONLY = {"release", "auto"}
REFERENCES = {f.stem for f in (ROOT / "plugins/agentcraft/references").rglob("*.md")}


def parse(text, skills):
    """Prompts per heading, as dicts. A line that cannot be read is an error, not a skipped prompt."""
    cases, skill, should = [], None, None
    for line in text.splitlines():
        if line.startswith("## "):
            skill, should, n = line[3:].strip(), None, 0
            assert skill in skills, f"unknown skill: {skill}"
        elif line.startswith("Should"):
            should = "not" not in line
        elif skill and line.startswith("- "):
            m = re.fullmatch(r"- (.+) \(([^()]+)\)", line)
            assert m and should is not None, f"cannot read: {line}"
            names, _, note = m[2].partition(":")
            repo, *extra = [x.strip() for x in names.split(",")]
            other = next((x for x in extra if x in skills or x == "none"), None)
            attached = re.search(r"`(.+)`", note)[1] if "attached" in extra else None
            unknown = set(extra) - {other, "edits", "attached"}
            assert repo in REPOS and not unknown and not (should and other), f"cannot read: {line}"
            n += 1
            want = skill if should else other
            cases.append({"id": f"{skill}/{n}", "skill": skill, "should": should, "want": want, "prompt": m[1],
                          "repo": repo, "attached": attached, "edits": want == "build" or "edits" in extra})
    return cases


def read_transcript(lines):
    """What happened in one session. `loaded` holds only skills whose Skill call succeeded."""
    init, result, asked, failed, reads, turns = {}, {}, {}, set(), set(), []
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "system" and d.get("subtype") == "init":
            init = init or d
        elif d.get("type") == "result":
            result = d
        elif d.get("type") in ("assistant", "user") and isinstance(d["message"]["content"], list):
            if d["type"] == "assistant" and d["message"].get("id") not in turns:
                turns.append(d["message"].get("id"))
            for c in d["message"]["content"]:
                if c.get("type") == "tool_use" and c["name"] == "Skill":
                    asked[c["id"]] = (c["input"].get("skill", ""), len(turns))
                elif c.get("type") == "tool_use" and c["name"] in ("Read", "Bash"):
                    text = c["input"].get("file_path") or c["input"].get("command", "")
                    reads |= REFERENCES & set(re.findall(r"([\w-]+)\.md", text)) if "references" in text else set()
                elif c.get("type") == "tool_result" and c.get("is_error"):
                    failed.add(c["tool_use_id"])
    ok = [v for k, v in asked.items() if k not in failed]
    own = {}
    for name, turn in ok:
        if name.startswith("agentcraft:"):
            own.setdefault(name.split(":")[1], turn)
    plugins = [p for p in init.get("plugins", []) if p.get("path") != "builtin"]
    return {
        "loaded": own,
        "refused": sorted({v[0] for k, v in asked.items() if k in failed}),
        "other_skills": sorted({n for n, _ in ok if not n.startswith("agentcraft:")}),
        "packs": sorted(reads),
        "plugins": [(p["name"], p.get("version")) for p in plugins],
        "listed": sorted(s.split(":")[1] for s in init.get("skills", []) if s.startswith("agentcraft:")),
        "model": init.get("model"), "claude_code": init.get("claude_code_version"),
        "ended": result.get("subtype", "no result"), "error": bool(result.get("is_error")),
        "message": str(result.get("result", ""))[:200],
        "seconds": round(result.get("duration_ms", 0) / 1000), "usd": result.get("total_cost_usd", 0),
    }


def not_run(s, version, skills):
    """Why this session says nothing about the skills, or an empty string."""
    if s["ended"] != "error_max_turns" and (s["ended"] != "success" or s["error"]):
        return s["message"] or s["ended"]
    if s["plugins"] != [("agentcraft", version)]:
        return f"loaded plugins {s['plugins']}, expected only agentcraft {version}"
    if missing := skills - set(s["listed"]):
        return f"skills not offered: {', '.join(sorted(missing))}"
    return ""


def passed(case, loaded):
    if USER_ONLY & set(loaded) or (not case["should"] and case["skill"] in loaded):
        return False
    if case["want"] == "none":
        return not loaded
    return case["want"] is None or case["want"] in loaded


def verdict(outcomes, runs):
    """`outcomes` holds True or False for each session that ran."""
    if len(outcomes) < runs:
        return "not run" if not outcomes else "incomplete"
    return "pass" if all(outcomes) else "flaky" if any(outcomes) else "fail"


def make_repo(source, target):
    """A git repo with the project on main and the open change on a branch."""
    git = ["git", "-c", "user.name=dev", "-c", "user.email=dev@example.com", "-c", "commit.gpgsign=false"]
    steps = [("main", "Current version"), ("branch", "Work in progress")]
    subprocess.run(["git", "init", "-q", "-b", "main", str(target)], check=True)
    for folder, message in steps:
        if folder == "branch":
            subprocess.run([*git, "switch", "-q", "-c", "feature/change"], cwd=target, check=True)
        shutil.copytree(source / folder, target, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
        subprocess.run([*git, "add", "-A"], cwd=target, check=True)
        subprocess.run([*git, "commit", "-q", "-m", message], cwd=target, check=True)


def digest(*parts):
    h = hashlib.sha256()
    for part in parts:
        files = sorted(f for f in part.rglob("*") if f.is_file()) if isinstance(part, Path) else []
        for f in files:
            if "__pycache__" not in f.parts:
                h.update(str(f.relative_to(part)).encode() + b"\0" + f.read_bytes() + b"\0")
        if not files:
            h.update(str(part).encode() + b"\0")
    return h.hexdigest()[:12]


def session(case, number, a, seal):
    """Run one session, or read back the finished one."""
    prompt = case["prompt"]
    if case["attached"]:
        prompt += "\n\n" + (HERE / case["attached"]).read_text(encoding="utf-8")
    mode = "acceptEdits" if case["edits"] else "plan"
    key = digest(prompt, REPOS[case["repo"]], mode, a.model, a.effort, a.max_turns, seal)
    transcript = a.work / f"{case['id'].replace('/', '-')}-{key}-{number}.jsonl"
    if transcript.exists():
        s = read_transcript(transcript.read_text(encoding="utf-8").splitlines())
        if not not_run(s, a.version, a.model_skills):
            return s
    cmd = ["claude", "-p", prompt, "--model", a.model, "--output-format", "stream-json", "--verbose",
           "--max-turns", str(a.max_turns), "--permission-mode", mode, "--plugin-dir", str(a.plugin),
           "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
           "--settings", json.dumps({"plansDirectory": "./.plans"})]  # keeps plan files out of ~/.claude
    if a.effort:
        cmd += ["--effort", a.effort]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_EFFORT"}
    with tempfile.TemporaryDirectory() as d:
        repo = Path(d) / REPOS[case["repo"]].name
        make_repo(REPOS[case["repo"]], repo)
        try:
            out = subprocess.run(cmd, cwd=repo, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                 timeout=a.minutes * 60).stdout
        except subprocess.TimeoutExpired:
            out = json.dumps({"type": "result", "subtype": "timeout", "is_error": True})
    transcript.write_text(out, encoding="utf-8")
    return read_transcript(out.splitlines())


def table(cases, sessions, a):
    rows, count, ran = [], {}, []
    for case in cases:
        outcomes, notes = [], []
        for s in sessions[case["id"]]:
            if why := not_run(s, a.version, a.model_skills):
                notes.append(f"not run: {why}")
                continue
            ran.append(s)
            outcomes.append(passed(case, s["loaded"]))
            loaded = ", ".join(f"{k} (turn {t})" for k, t in s["loaded"].items()) or "none"
            if s["packs"]:
                loaded += f"; read {', '.join(s['packs'])}"
            if s["other_skills"]:
                loaded += f"; other: {', '.join(s['other_skills'])}"
            if s["refused"]:
                loaded += f"; refused: {', '.join(s['refused'])}"
            notes.append(loaded)
        v = verdict(outcomes, a.runs)
        count[v] = count.get(v, 0) + 1
        want = case["want"] or f"not {case['skill']}"
        cells = [case["id"], case["prompt"], case["repo"], want, v, " / ".join(notes)]
        rows.append("| " + " | ".join(c.replace("|", "\\|").replace("\n", " ") for c in cells) + " |")
    started = sum(len(s) for s in sessions.values())
    lines = [f"# Trigger results, agentcraft {a.version}", "",
             f"- Prompts: {len(cases)}. " + ", ".join(f"{k}: {n}" for k, n in sorted(count.items())),
             f"- Sessions: {len(ran)} of {started} ran, {a.runs} per prompt, at most {a.max_turns} turns each",
             f"- Model: {', '.join(sorted({s['model'] for s in ran})) or a.model}, effort: {a.effort or 'default'}",
             f"- Claude Code: {', '.join(sorted({s['claude_code'] for s in ran})) or 'unknown'}",
             f"- Plugin text: {a.plugin_digest}"]
    if ran:
        lines.append(f"- Per session on average: {sum(s['seconds'] for s in ran) / len(ran):.0f} seconds, "
                     f"${sum(s['usd'] for s in ran) / len(ran):.2f} list price")
    return "\n".join([*lines, "", "| id | prompt | repo | expected | verdict | loaded, per run |", "|" + "---|" * 6,
                      *rows]) + "\n"


def selftest(cases, skills):
    """Every verdict must be able to come out both ways."""
    assert {c["skill"] for c in cases} == skills, "a skill has no prompts"
    assert len({(c["id"]) for c in cases}) == len(cases)
    for c in cases:
        assert not c["attached"] or (HERE / c["attached"]).is_file(), c["attached"]

    use = skills - USER_ONLY

    def transcript(*calls, fail=(), **result):
        init = {"type": "system", "subtype": "init", "model": "m", "claude_code_version": "1",
                "plugins": [{"name": "agentcraft", "version": "1.0", "path": "/x"}, {"name": "b", "path": "builtin"}],
                "skills": [f"agentcraft:{s}" for s in use]}
        lines = [init]
        for i, name in enumerate(calls):
            lines.append({"type": "assistant", "message": {"id": f"m{i}", "content": [
                {"type": "tool_use", "id": f"t{i}", "name": "Skill", "input": {"skill": name}}]}})
            lines.append({"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": f"t{i}", "is_error": name in fail}]}})
        lines.append({"type": "result", "subtype": "success", "is_error": False, **result})
        return [json.dumps(x) for x in lines]

    s = read_transcript(transcript("agentcraft:design", "run", "agentcraft:build"))
    assert s["loaded"] == {"design": 1, "build": 3} and s["other_skills"] == ["run"]
    s = read_transcript(transcript("agentcraft:release", fail=("agentcraft:release",)))
    assert s["loaded"] == {} and s["refused"] == ["agentcraft:release"]

    for name, tool_input in (("Read", {"file_path": "/x/references/platforms/foundry.md"}),
                             ("Bash", {"command": "cd /x/references && cat platforms/foundry.md README.md"})):
        line = json.dumps({"type": "assistant", "message": {"id": "m", "content": [
            {"type": "tool_use", "id": "t", "name": name, "input": tool_input}]}})
        assert read_transcript([line])["packs"] == ["foundry"], name

    ok = read_transcript(transcript())
    assert not_run(ok, "1.0", use) == ""
    assert not_run(read_transcript(transcript(subtype="error_max_turns", is_error=True)), "1.0", use) == ""
    assert not_run(read_transcript(transcript(is_error=True, result="Authentication error")), "1.0", use)
    assert not_run(read_transcript([]), "1.0", use)
    assert not_run(ok, "2.0", use)
    assert not_run({**ok, "plugins": ok["plugins"] + [("agentcraft", "0.9")]}, "1.0", use)
    assert not_run({**ok, "listed": ["build"]}, "1.0", use)

    should = {"skill": "build", "should": True, "want": "build"}
    instead = {"skill": "build", "should": False, "want": "design"}
    none = {"skill": "test", "should": False, "want": "none"}
    never = {"skill": "auto", "should": False, "want": None}
    for case, loaded, good in [
            (should, ["build"], True), (should, ["design", "build"], True), (should, [], False), (should, ["test"], False),
            (instead, ["design"], True), (instead, [], False), (instead, ["design", "build"], False),
            (none, [], True), (none, ["review"], False),
            (never, ["review"], True), (never, [], True), (never, ["auto"], False), (should, ["build", "release"], False)]:
        assert passed(case, loaded) is good, (case, loaded)
    assert [verdict(o, 2) for o in ([True, True], [False, False], [True, False], [True], [])] == \
        ["pass", "fail", "flaky", "incomplete", "not run"]
    for bad in ("- No brackets", "- Unknown repo (cloud)", "- Unknown word (agent, desing)"):
        try:
            parse(f"## build\nShould not load:\n{bad}", skills)
        except AssertionError:
            continue
        raise SystemExit(f"accepted: {bad}")
    for name, source in REPOS.items():
        with tempfile.TemporaryDirectory() as d:
            make_repo(source, Path(d) / "r")
            diff = subprocess.run(["git", "diff", "--stat", "main"], cwd=Path(d) / "r", capture_output=True, text=True)
            assert diff.stdout, f"no open change in the {name} repo"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--selftest", action="store_true", help="free: no sessions")
    p.add_argument("--work", type=Path)
    p.add_argument("--model")
    p.add_argument("--effort")
    p.add_argument("--only", default="", help="comma-separated ids or headings")
    p.add_argument("--runs", type=int, default=2)
    p.add_argument("--max-turns", type=int, default=6)
    p.add_argument("--parallel", type=int, default=3)
    p.add_argument("--minutes", type=int, default=10, help="time limit per session")
    p.add_argument("--plugin", type=Path, default=ROOT / "plugins" / "agentcraft")
    p.add_argument("--general", type=Path, help="another folder with main/ and branch/ for the general prompts")
    p.add_argument("--save", action="store_true", help="write the table to tests/results")
    a = p.parse_args()

    a.plugin = a.plugin.resolve()
    if a.general:
        REPOS["general"] = a.general.resolve()
    skills = {f.parent.name for f in a.plugin.glob("skills/*/SKILL.md")}
    cases = parse((HERE / "triggers.md").read_text(encoding="utf-8"), skills)
    if a.selftest:
        selftest(cases, skills)
        print(f"{len(cases)} prompts read, self-test passed")
        return 0
    if not a.work or not a.model:
        p.error("--work and --model are required")
    a.work = a.work.resolve()
    if ROOT in (a.work, *a.work.parents):
        p.error("--work must be outside this repo")
    a.work.mkdir(parents=True, exist_ok=True)
    a.version = json.loads((a.plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    a.plugin_digest = digest(a.plugin)
    a.model_skills = skills - USER_ONLY
    only = {x.strip() for x in a.only.split(",") if x.strip()}
    if unknown := only - {c["id"] for c in cases} - skills:
        p.error(f"unknown: {', '.join(sorted(unknown))}")
    if a.save and only:
        p.error("--save is for a full run, without --only")
    cases = [c for c in cases if not only or only & {c["id"], c["skill"]}]

    sessions = {c["id"]: [] for c in cases}
    with cf.ThreadPoolExecutor(a.parallel) as pool:
        jobs = {pool.submit(session, c, n, a, a.plugin_digest): c for c in cases for n in range(1, a.runs + 1)}
        for job in cf.as_completed(jobs):
            case, s = jobs[job], job.result()
            sessions[case["id"]].append(s)
            why = not_run(s, a.version, a.model_skills)
            print(f"{case['id']:24} {'NOT RUN: ' + why if why else 'ok' if passed(case, s['loaded']) else 'WRONG'} "
                  f"{list(s['loaded'])} {s['seconds']}s ${s['usd']:.2f}", flush=True)
    text = table(cases, sessions, a)
    print("\n" + text)
    if a.save:
        model = re.sub(r"[^\w.-]", "-", a.model)
        target = HERE / "results" / f"triggers-{a.version}-{model}.md"
        target.parent.mkdir(exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print("saved:", target)
    return 1 if any(not_run(s, a.version, a.model_skills) for ss in sessions.values() for s in ss) else 0


if __name__ == "__main__":
    sys.exit(main())
