# agentcraft-hooks

Companion to the `agentcraft` plugin. That plugin holds text only, so it cannot block or check anything. This one can. It needs Python 3 and runs nothing over the network.

| Hook | What it does |
|---|---|
| Before a Bash command | Blocks a PR merge, `git reset --hard`, `git clean -f`, a force push and a push to the production branch. Asks before a `pac` command that names prod. |
| Before Claude stops | Runs your checks when there are uncommitted changes or committed work has changed since the start of the session or the last check, by a pull or a branch switch too. A failure sends Claude back, three times at most. The checks get 300 seconds. Does nothing until you set `DEV_CHECK` or add a `meetcheck.json`. |

Install:

```
/plugin marketplace add Matthijs-utf8/agentcraft
/plugin install agentcraft@agentcraft
/plugin install agentcraft-hooks@agentcraft
```

## Settings

In the repo's `.claude/settings.json`, all optional:

```json
{
  "env": {
    "DEV_CHECK": "<the repo's level-1 command>",
    "DEV_ASK": "<regex for commands that reach prod; default a pac command that names prod>",
    "DEV_PROTECTED": "main|master"
  }
}
```

The guard reads the text of a command. A script or an alias gets past it, and a commit message that quotes a blocked command is blocked too. Branch protection stays the wall.

## Check a measurement

Add a `meetcheck.json` to a repo where you measure improvements:

```json
{ "measure": "python3 eval.py", "subject": ["prompt.md"], "data": ["data/*.jsonl"] }
```

`measure` prints the score, `subject` is what you improve, `data` (optional) are the datasets. Before Claude stops, `scripts/meetcheck.py` then checks for overlap between datasets, a gate that cannot fail, a constant answer that scores nearly as well, unit tests that cannot fail, and the spread over three runs. It runs `measure` several times, so use it where that is cheap.

## Licence

MIT, see `LICENSE`.
