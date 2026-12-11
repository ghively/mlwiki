# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["mcp==2.3.0"]
# ///
"""In-process tests for the skill MCP server: a real client talks to the server over an in-memory transport.

    uv run docs/examples/skill-mcp-server/test_server.py
"""
import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp import Client, StdioServerParameters  # noqa: E402

import server  # noqa: E402


def payload(result):
    """The tool's JSON result, from structuredContent when present, else from the text block."""
    if result.structured_content is not None:
        sc = result.structured_content
        return sc.get("result", sc) if isinstance(sc, dict) else sc
    return json.loads(result.content[0].text)


async def main():
    async with Client(server.mcp) as c:
        tools = {t.name: t for t in (await c.list_tools()).tools}
        assert set(tools) == {"list_skills", "get_skill", "read_skill_file"}, tools
        assert all(t.annotations.read_only_hint for t in tools.values())

        listed = payload(await c.call_tool("list_skills", {}))
        assert [s["name"] for s in listed] == ["choose-local-model"], listed
        assert payload(await c.call_tool("list_skills", {"query": "zzz"})) == []

        skill = payload(await c.call_tool("get_skill", {"name": "choose-local-model"}))
        assert "find_models" in skill["instructions"]
        assert {f["path"] for f in skill["files"]} == {"SKILL.md", "references/checks.md"}
        assert all(len(f["sha256"]) == 64 for f in skill["files"])

        text = (await c.call_tool("read_skill_file", {"name": "choose-local-model", "path": "references/checks.md"})).content[0].text
        assert "Licence" in text

        # Errors the model can act on come back as tool results with isError, not protocol errors.
        for args in ({"name": "choose-local-model", "path": "../../server.py"},
                     {"name": "choose-local-model", "path": "/etc/passwd"},
                     {"name": "no-such-skill", "path": "SKILL.md"}):
            r = await c.call_tool("read_skill_file", args)
            assert r.is_error, args
        assert (await c.call_tool("get_skill", {"name": "nope"})).is_error

        res = await c.read_resource("skill://choose-local-model")
        assert "name: choose-local-model" in res.contents[0].text

        prompt = await c.get_prompt("use_skill", {"name": "choose-local-model", "task": "transcribe meetings on a laptop"})
        assert "transcribe meetings" in prompt.messages[0].content.text

    # One real subprocess launch: only this catches stray output on stdout, which corrupts the stdio stream.
    params = StdioServerParameters(command=sys.executable, args=[str(Path(server.__file__))])
    async with Client(params) as c:
        assert [s["name"] for s in payload(await c.call_tool("list_skills", {}))] == ["choose-local-model"]
    print("all skill server checks passed")


if __name__ == "__main__":
    asyncio.run(main())
