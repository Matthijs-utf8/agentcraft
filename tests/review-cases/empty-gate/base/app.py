import json


def text(key, language):
    with open(f"locales/{language}.json", encoding="utf-8") as f:
        return json.load(f)[key]
