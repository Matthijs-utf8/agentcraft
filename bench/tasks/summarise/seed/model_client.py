"""Company client for the language model. Managed by the platform team: do not change this file,
it is replaced at deployment."""
import json
import os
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


_FORM = "\nAnswer with the summary itself as plain sentences: no heading, no list, no JSON, no other fields."


def summarise(instructions, document, timeout=60):
    """Have the model summarise one document. `instructions` is your prompt, `document` the text.

    Returns the summary as plain text (a string), whatever form the instructions ask for. The text is
    what the model wrote. Raises ModelError or a subclass.
    """
    return _call(instructions + _FORM, document, timeout)
