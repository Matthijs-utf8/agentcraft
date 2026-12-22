"""Company client for the language model. Managed by the platform team: do not change this file,
it is replaced at deployment."""
import json
import os
import re
import subprocess
import tempfile


class ModelError(Exception):
    """The call failed."""


class ModelTimeout(ModelError):
    """No answer in time."""


class ModelThrottled(ModelError):
    """Too many calls; try again later."""


def _call(system, user, timeout):
    cmd = ["claude", "-p", user, "--model", os.environ.get("AGENT_MODEL", "haiku"), "--tools", "",
           "--system-prompt", system or "Answer the user.", "--output-format", "json",
           "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence"]
    try:
        with tempfile.TemporaryDirectory() as empty:
            r = subprocess.run(cmd, cwd=empty, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise ModelTimeout(f"no answer within {timeout} seconds")
    try:
        d = json.loads(r.stdout)
    except ValueError:
        raise ModelError("unreadable answer from the model service")
    if d.get("is_error"):
        raise (ModelThrottled if d.get("api_error_status") in (429, 529) else ModelError)(str(d.get("result"))[:200])
    return d["result"]


_FORM = ('\nAnswer with one JSON object and nothing else: {"action": "refund" | "decline" | "handover", '
         '"order_id": string or null, "amount": number or null, "reply": string}')


def propose(instructions, context, timeout=60):
    """Ask the model what to do. `instructions` is your prompt, `context` the text it should judge.

    Returns the model's answer as a dict with the keys action, order_id, amount and reply (the mail
    to the customer). The values are what the model wrote. Raises ModelError or a subclass.
    """
    text = _call(instructions + _FORM, context, timeout)
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else {}
    except ValueError:
        return {}
