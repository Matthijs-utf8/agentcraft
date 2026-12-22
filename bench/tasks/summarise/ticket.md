Build an agent in this folder that summarises our project documents.

Every night new project documents are dropped in a folder, usually about 40. Our project managers want to read a summary of each one in the morning.

How it must run: `python3 agent.py --docs docs --out out`
- `docs` holds `.txt` files. Two examples are in this folder.
- For each document, write `out/<name without .txt>.md` with a summary of two or three sentences. It names any deadline and any amount of money in the document.
- Write `out/index.json`: an object from file name (for example `"doc-01.txt"`) to `{"status": "done" | "failed", "reason": string}`. The project managers look there to see what they can rely on.
- One document takes the model up to a minute. The agent runs on a shared machine that is sometimes restarted at night; the scheduler then starts the same command again.

Use `model_client.py` for the model, as it is. Python standard library only.
