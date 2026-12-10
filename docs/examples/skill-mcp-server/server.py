# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["mcp==2.3.0"]
# ///
"""A skill MCP server: serves Agent Skills (SKILL.md folders) to MCP clients that cannot load skills natively.

    uv run docs/examples/skill-mcp-server/server.py            # stdio, skills from ./skills next to this file
    SKILLS_DIR=/path/to/skills uv run .../server.py

What it exposes (see docs/guides/building-mcp-servers.md, section 8):
- tools      list_skills, get_skill, read_skill_file   (read-only, closed-world, small outputs)
- resources  skill://{name}                             (the SKILL.md text, for hosts that browse resources)
- prompts    use_skill                                  (a user picks a skill for a task)

It never runs a skill's scripts: it only returns text. Running them is the host's decision, with user approval.
"""
import hashlib
import os
import re
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import ToolAnnotations

ROOT = Path(os.environ.get("SKILLS_DIR") or Path(__file__).resolve().parent / "skills").resolve()
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")          # Agent Skills name rule: lowercase, digits, hyphens
MAX_NAME, MAX_DESC = 64, 1024
MAX_FILE_BYTES = 256 * 1024                             # keep tool results small; larger files are refused
READ_ONLY = ToolAnnotations(readOnlyHint=True, openWorldHint=False)

mcp = MCPServer(
    "skills",
    instructions="Call list_skills to see what skills exist, get_skill to load one before doing its task, "
                 "and read_skill_file only for files the skill's instructions mention.",
)


def parse(path):
    """Split SKILL.md into frontmatter (a flat key: value block) and body. Returns None if it is not a valid skill."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip("\"'")
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not (NAME.match(name) and len(name) <= MAX_NAME and name == path.parent.name and 0 < len(desc) <= MAX_DESC):
        return None
    return meta, m.group(2)


def skills():
    """Every valid skill under ROOT, by name. Read fresh on each call so edits show up without a restart."""
    out = {}
    for p in sorted(ROOT.glob("*/SKILL.md")):
        parsed = parse(p)
        if parsed:
            out[parsed[0]["name"]] = (p.parent, *parsed)
    return out


def find(name):
    found = skills().get(name)
    if not found:
        raise ToolError(f"No skill named {name!r}. Call list_skills for the names that exist.")
    return found


def manifest(folder):
    """Every file in the skill with its size and SHA-256, so a host can pin what it approved."""
    files = []
    for f in sorted(folder.rglob("*")):
        if f.is_file() and not f.is_symlink():
            data = f.read_bytes()
            files.append({"path": f.relative_to(folder).as_posix(), "size": len(data),
                          "sha256": hashlib.sha256(data).hexdigest()})
    return files


@mcp.tool(annotations=READ_ONLY)
def list_skills(query: str = "") -> list[dict]:
    """List available skills as name and description. Pass a word in `query` to filter, e.g. "model".
    Use this first; then call get_skill with one name."""
    q = query.lower().strip()
    return [{"name": n, "description": meta["description"]}
            for n, (_, meta, _) in skills().items()
            if not q or q in n or q in meta["description"].lower()]


@mcp.tool(annotations=READ_ONLY)
def get_skill(name: str) -> dict:
    """Load one skill: its instructions (the SKILL.md body), frontmatter and file list with SHA-256 digests.
    `name` is a skill name from list_skills, e.g. "choose-local-model"."""
    folder, meta, body = find(name)
    return {"name": name, "frontmatter": meta, "instructions": body.strip(), "files": manifest(folder)}


@mcp.tool(annotations=READ_ONLY)
def read_skill_file(name: str, path: str) -> str:
    """Read one supporting file of a skill as text, e.g. path "references/checks.md".
    Only files listed by get_skill can be read; paths outside the skill folder are refused."""
    folder = find(name)[0].resolve()
    target = (folder / path).resolve()
    if not target.is_relative_to(folder) or not target.is_file() or target.is_symlink():
        raise ToolError(f"{path!r} is not a file of skill {name!r}. Use a path from get_skill's file list.")
    if target.stat().st_size > MAX_FILE_BYTES:
        raise ToolError(f"{path!r} is larger than {MAX_FILE_BYTES // 1024} KB and is not returned.")
    try:
        return target.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise ToolError(f"{path!r} is not a text file.") from None


@mcp.resource("skill://{name}", mime_type="text/markdown")
def skill_resource(name: str) -> str:
    """The SKILL.md of one skill. Reading it does not activate the skill; the host decides that."""
    return (find(name)[0] / "SKILL.md").read_text(encoding="utf-8")


@mcp.prompt()
def use_skill(name: str, task: str) -> str:
    """Start a task with a chosen skill's instructions in front of it."""
    _, meta, body = find(name)
    return f"Follow the skill \"{name}\" ({meta['description']}).\n\n{body.strip()}\n\nTask: {task}"


if __name__ == "__main__":
    mcp.run()
