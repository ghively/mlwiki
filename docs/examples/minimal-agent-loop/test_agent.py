#!/usr/bin/env python3
"""Tests agent.py against a scripted fake OpenAI-compatible server. No model needed.

    python3 test_agent.py
"""
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

SCRIPT = []      # replies the fake server sends, in order
RECEIVED = []    # request bodies it got


class Fake(BaseHTTPRequestHandler):
    def do_POST(self):
        RECEIVED.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        body = json.dumps({"choices": [{"message": SCRIPT.pop(0)}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def call(name, args, i="c1"):
    return {"id": i, "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}


def script(*replies):
    SCRIPT[:] = list(replies)
    RECEIVED.clear()


server = HTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()
os.environ["BASE_URL"] = f"http://127.0.0.1:{server.server_port}/v1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agent  # noqa: E402

quiet = lambda *a: None  # noqa: E731

# 1. tool call, then an answer; the tool result goes back with the call's id
script({"tool_calls": [call("multiply", {"a": 17, "b": 23})]}, {"content": "391"})
answer, reason = agent.run("17*23?", log=quiet)
assert (answer, reason) == ("391", "answered"), (answer, reason)
tool_msg = RECEIVED[1]["messages"][-1]
assert tool_msg == {"role": "tool", "tool_call_id": "c1", "content": "391"}, tool_msg
assert {t["function"]["name"] for t in RECEIVED[0]["tools"]} == {"multiply", "utc_now", "delete_note"}

# 2. bad arguments come back as an error the model can fix
script({"tool_calls": [call("multiply", {"a": "17"})]}, {"content": "sorry"})
agent.run("x", log=quiet)
assert RECEIVED[1]["messages"][-1]["content"] == "error: missing argument: b"
script({"tool_calls": [call("multiply", {"a": "x", "b": 2})]}, {"content": "sorry"})
agent.run("x", log=quiet)
assert RECEIVED[1]["messages"][-1]["content"] == "error: argument a must be a number"
script({"tool_calls": [call("nope", {})]}, {"content": "sorry"})
agent.run("x", log=quiet)
assert RECEIVED[1]["messages"][-1]["content"] == "error: no tool named nope"

# 3. the same call twice stops the loop
script({"tool_calls": [call("utc_now", {})]}, {"tool_calls": [call("utc_now", {}, "c2")]})
answer, reason = agent.run("x", log=quiet)
assert answer is None and reason.startswith("stopped: repeated call to utc_now"), reason

# 4. the step cap holds even when every call differs
script(*[{"tool_calls": [call("multiply", {"a": i, "b": 1})]} for i in range(agent.MAX_STEPS)])
answer, reason = agent.run("x", log=quiet)
assert reason == f"stopped: reached {agent.MAX_STEPS} steps", reason

# 5. a state-changing tool runs only when the approval function says yes
script({"tool_calls": [call("delete_note", {"name": "a"})]}, {"content": "ok"})
agent.run("x", log=quiet)  # default approve: no
assert RECEIVED[1]["messages"][-1]["content"].startswith("error: a person declined")
script({"tool_calls": [call("delete_note", {"name": "a"})]}, {"content": "ok"})
agent.run("x", approve=lambda n, a: True, log=quiet)
assert RECEIVED[1]["messages"][-1]["content"] == "deleted a"

server.shutdown()
print("all agent loop checks passed")
