"""Build the ZIP that OpenAI's plugin portal takes (Agent Plugins format).

Usage: python tools/build_chatgpt_zip.py [out.zip]

Reads plugin/: the OpenAI manifests (plugin.json, mcp.json), assets/ and skills/.
The Claude files (.claude-plugin/, .mcp.json, README.md) are left out: OpenAI
does not read them, and the Claude directory reads this repo directly.
"""

import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"


def main() -> None:
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    json.loads((PLUGIN / "mcp.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / f"rocalyn-edge-chatgpt-{version}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)

    files = [PLUGIN / "plugin.json", PLUGIN / "mcp.json"]
    files += sorted((PLUGIN / "assets").glob("*.png"))
    files += sorted((PLUGIN / "skills").rglob("SKILL.md"))

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(PLUGIN).as_posix())

    with zipfile.ZipFile(out) as z:
        for i in z.infolist():
            print(i.filename, i.file_size)
    print(out)


if __name__ == "__main__":
    main()
