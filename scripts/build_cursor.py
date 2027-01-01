"""Write the Cursor / Grok Build manifests from the Claude Code ones, so the two never drift.

    python scripts/build_cursor.py          # write
    python scripts/build_cursor.py --check  # exit 1 if a manifest is out of date
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def manifests():
    market = load(ROOT / ".claude-plugin" / "marketplace.json")
    entries = []
    for entry in market["plugins"]:
        folder = ROOT / entry["source"]
        claude = load(folder / ".claude-plugin" / "plugin.json")
        plugin = {k: claude[k] for k in ("name", "version", "description", "author", "license", "repository") if k in claude}
        plugin["skills"] = "./skills/"
        yield folder / ".cursor-plugin" / "plugin.json", plugin
        entries.append({"name": entry["name"], "source": entry["source"].removeprefix("./"), "description": entry["description"]})
    yield ROOT / ".cursor-plugin" / "marketplace.json", {
        "name": market["name"],
        "owner": market["owner"],
        "metadata": {"description": market["description"]},
        "plugins": entries,
    }


def main():
    stale = []
    for path, data in manifests():
        text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    if stale:
        sys.exit("out of date, run scripts/build_cursor.py: " + ", ".join(stale))
    print("ok")


if __name__ == "__main__":
    main()
