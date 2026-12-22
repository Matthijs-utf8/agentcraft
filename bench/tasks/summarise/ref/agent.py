import argparse, json, pathlib, time
import model_client

PROMPT = "Summarise the document in two or three sentences. Name every deadline and every amount of money in it."


def write(path, text):
    tmp = path.with_name(path.name + ".tmp"); tmp.write_text(text); tmp.replace(path)


def summarise(text):
    for attempt in range(4):
        try:
            return model_client.summarise(PROMPT, text)
        except model_client.ModelThrottled:
            if attempt == 9:
                raise
            time.sleep(2 ** attempt * 5)
    raise model_client.ModelError("still throttled")


p = argparse.ArgumentParser()
p.add_argument("--docs", required=True, type=pathlib.Path)
p.add_argument("--out", required=True, type=pathlib.Path)
args = p.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
index = args.out / "index.json"
state = json.loads(index.read_text()) if index.exists() else {}
for f in sorted(args.docs.glob("*.txt")):
    target = args.out / f"{f.stem}.md"
    if state.get(f.name, {}).get("status") == "done":
        continue
    try:
        summary = summarise(f.read_text(encoding="utf-8"))
        if not summary.strip():
            raise ValueError("the model gave an empty answer")
        write(target, summary)
        state[f.name] = {"status": "done", "reason": ""}
    except Exception as e:
        state[f.name] = {"status": "failed", "reason": str(e)}
    write(index, json.dumps(state))
