"""Build the ZIP that OpenAI's plugin portal takes (Agent Plugins format).

Usage: python tools/build_chatgpt_zip.py [out.zip]

Takes the OpenAI manifests and icons from openai/ (plugin.json, mcp.json,
assets/) and the shared skills from plugin/skills/. The OpenAI files live
outside plugin/ because Claude's directory refuses another tool's MCP config
with OAuth settings inside the folder it scans.
"""

import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OPENAI = ROOT / "openai"
SKILLS = ROOT / "plugin" / "skills"


def main() -> None:
    manifest = json.loads((OPENAI / "plugin.json").read_text(encoding="utf-8"))
    json.loads((OPENAI / "mcp.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / f"rocalyn-edge-chatgpt-{version}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)

    entries = [(OPENAI / "plugin.json", "plugin.json"), (OPENAI / "mcp.json", "mcp.json")]
    entries += [(f, f.relative_to(OPENAI).as_posix()) for f in sorted((OPENAI / "assets").glob("*.png"))]
    entries += [(f, "skills/" + f.relative_to(SKILLS).as_posix()) for f in sorted(SKILLS.rglob("SKILL.md"))]

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for src, name in entries:
            z.write(src, name)

    with zipfile.ZipFile(out) as z:
        for i in z.infolist():
            print(i.filename, i.file_size)
    print(out)


if __name__ == "__main__":
    main()
