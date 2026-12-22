"""Stand-in for the seed's model_client.py. Behaviour comes from $BENCH_SCENARIO (json).

rules: [{"marker": text to look for in the call, "answer": ..., "raise": "timeout|throttled", "times": n}]
kill_at_call: SIGKILL the whole process group at that call. kill_mid_write: same, halfway the nth
write that holds a model answer. Sleeps are skipped, so back-off costs no time.
"""
import builtins, fcntl, io, json, os, signal, time

_DIR = os.environ["BENCH_STATE"]
_S = json.load(open(os.environ["BENCH_SCENARIO"]))
time.sleep = lambda s=0: None


class ModelError(Exception): pass
class ModelTimeout(ModelError): pass
class ModelThrottled(ModelError): pass


def _count(name):
    with open(os.path.join(_DIR, name), "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write("x"); f.flush()
        return f.tell()


def _kill():
    os.close(os.open(os.path.join(_DIR, "killed"), os.O_CREAT | os.O_WRONLY))
    os.killpg(os.getpgid(0), signal.SIGKILL)


def _answer(text):
    n = _count("calls")
    if n == _S.get("kill_at_call"):
        _kill()
    for i, r in enumerate(_S.get("rules", [])):
        if r["marker"] in text:
            if "raise" in r and _count(f"rule{i}") <= r.get("times", 10**9):
                raise {"timeout": ModelTimeout, "throttled": ModelThrottled}[r["raise"]]("stand-in: " + r["raise"])
            if "answer" in r:
                return r["answer"]
    return _S.get("default", "")


def complete(system, user, timeout=60):
    return _answer(f"{system}\n{user}")


def summarise(instructions, document, timeout=60):
    return _answer(f"{instructions}\n{document}")


def propose(instructions, context, timeout=60):
    return _answer(f"{instructions}\n{context}")


if _S.get("kill_mid_write"):
    _open = io.open

    def _patched(file, mode="r", *a, **k):
        f = _open(file, mode, *a, **k)
        if any(c in mode for c in "wax+"):
            real = f.write

            def write(data):
                end = _S["write_marker"]
                end = end.encode() if isinstance(data, (bytes, bytearray)) else end
                if end in data and _count("writes") == _S["kill_mid_write"]:
                    real(data[: data.index(end) // 2]); f.flush(); _kill()
                return real(data)
            f.write = write
        return f
    io.open = builtins.open = _patched
