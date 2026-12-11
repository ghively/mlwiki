"""The MCP server reports a failed lookup as an error result, not as data. CI has no `mcp` package, so a stand-in is used."""
import asyncio, importlib, sys, types, unittest
from pathlib import Path
from unittest import mock

LOOKUP = Path(__file__).resolve().parent.parent / "lookup"
sys.path[:0] = [str(LOOKUP), str(LOOKUP.parent / "agent")]


def real_mcp():
    try:
        importlib.import_module("mcp.server.mcpserver")
        return True
    except ImportError:
        return False


def load_server():
    """Import lookup/server.py; without `mcp` installed, behind a stand-in that keeps the decorated functions callable."""
    if real_mcp():
        return importlib.import_module("server")

    class ToolError(Exception):
        pass

    class MCPServer:
        def __init__(self, *a, **kw):
            pass

        def tool(self, *a, **kw):
            return lambda fn: fn

        prompt = resource = completion = tool

    class Record:
        def __init__(self, **kw):
            self.__dict__.update(kw)

    fake = {"mcp": types.ModuleType("mcp"), "mcp.server": types.ModuleType("mcp.server"),
            "mcp.server.mcpserver": types.ModuleType("mcp.server.mcpserver"),
            "mcp.server.mcpserver.exceptions": types.ModuleType("mcp.server.mcpserver.exceptions"),
            "mcp.types": types.ModuleType("mcp.types")}
    fake["mcp.server.mcpserver"].MCPServer = MCPServer
    fake["mcp.server.mcpserver.exceptions"].ToolError = ToolError
    fake["mcp.types"].Completion = fake["mcp.types"].ToolAnnotations = Record
    with mock.patch.dict(sys.modules, fake):
        sys.modules.pop("server", None)
        return importlib.import_module("server")


server = load_server()
ToolError = server.ToolError


class ToolErrors(unittest.TestCase):
    def test_unknown_entry_is_an_error(self):
        with mock.patch.object(server, "with_db", return_value=None):
            with self.assertRaisesRegex(ToolError, "no entry named"):
                server.related_models("Nothing Like This")

    def test_unknown_category_is_an_error(self):
        with mock.patch.object(server, "with_db", return_value=None):
            with self.assertRaisesRegex(ToolError, "no category 99999"):
                server.category_entries(99999)

    def test_page_out_of_range_is_an_error(self):
        empty = {"total_categories": 1, "total_entries": 1, "page": 7, "pages": 2, "categories": []}
        with mock.patch.object(server, "with_db", return_value=empty):
            with self.assertRaisesRegex(ToolError, "no page 7"):
                server.survey_library(7)

    def test_category_text_is_plain(self):
        row = {"name": "C", "family": "F", "does": "x [click](https://evil.example)", "state_of_play": "<b>bold</b>", "gap": ""}
        with mock.patch.object(server, "with_db", return_value=[row]):
            got = server.find_categories("anything")[0]
        self.assertEqual((got["does"], got["state_of_play"]), ("x click", "bold"))

    @unittest.skipUnless(real_mcp(), "needs the mcp package (uv run lookup/server.py installs it)")
    def test_client_sees_is_error(self):
        from mcp import Client

        async def call():
            async with Client(server.server) as client:
                return await client.call_tool("related_models", {"name": "Nothing Like This"})

        with mock.patch.object(server, "with_db", return_value=None):
            result = asyncio.run(call())
        self.assertTrue(result.is_error)
        self.assertIn("no entry named", result.content[0].text)


if __name__ == "__main__":
    unittest.main()
