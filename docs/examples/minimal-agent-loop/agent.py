#!/usr/bin/env python3
"""A minimal agent loop for a local OpenAI-compatible server (Ollama, llama.cpp, vLLM).

Standard library only. It shows the controls the agents guide recommends:
a hard step cap, a stop on repeated identical tool calls, argument checks in code,
tool errors returned to the model as text, and an approval gate, also in code,
for tools that change things.

    python3 agent.py "What is 17 * 23, and what time is it in UTC?"

Environment: BASE_URL (default http://localhost:11434/v1), MODEL (default qwen3:8b).
"""
import datetime
import json
import os
import sys
import urllib.request

BASE_URL = os.environ.get("BASE_URL", "http://localhost:11434/v1").rstrip("/")
MODEL = os.environ.get("MODEL", "qwen3:8b")
MAX_STEPS = 8


def multiply(a: float, b: float) -> str:
    return str(a * b)


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def delete_note(name: str) -> str:
    return f"deleted {name}"  # stands in for any action that changes state


# name -> (function, JSON schema for arguments, changes state?)
TOOLS = {
    "multiply": (multiply, {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                            "required": ["a", "b"]}, False),
    "utc_now": (utc_now, {"type": "object", "properties": {}, "required": []}, False),
    "delete_note": (delete_note, {"type": "object", "properties": {"name": {"type": "string"}},
                                  "required": ["name"]}, True),
}
TYPES = {"number": (int, float), "string": str, "integer": int, "boolean": bool}


def tool_specs():
    return [{"type": "function", "function": {"name": n, "description": f.__name__.replace("_", " "),
                                              "parameters": s}} for n, (f, s, _) in TOOLS.items()]


def check_args(schema, args):
    """Return an error message, or None when args match the schema's required keys and types."""
    if not isinstance(args, dict):
        return "arguments must be a JSON object"
    for key in schema["required"]:
        if key not in args:
            return f"missing argument: {key}"
    for key, value in args.items():
        spec = schema["properties"].get(key)
        if spec is None:
            return f"unknown argument: {key}"
        want = TYPES[spec["type"]]
        if isinstance(value, bool) and spec["type"] != "boolean" or not isinstance(value, want):
            return f"argument {key} must be a {spec['type']}"
    return None


def chat(messages):
    body = json.dumps({"model": MODEL, "messages": messages, "tools": tool_specs()}).encode()
    req = urllib.request.Request(f"{BASE_URL}/chat/completions", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.load(resp)["choices"][0]["message"]


def run_tool(call, approve):
    name = call["function"]["name"]
    if name not in TOOLS:
        return f"error: no tool named {name}"
    func, schema, changes_state = TOOLS[name]
    try:
        args = json.loads(call["function"].get("arguments") or "{}")
    except json.JSONDecodeError:
        return "error: arguments are not valid JSON"
    problem = check_args(schema, args)
    if problem:
        return f"error: {problem}"
    if changes_state and not approve(name, args):
        return "error: a person declined this action; do not retry it"
    return func(**args)


def run(task, approve=lambda name, args: False, log=print):
    """Run the loop. Returns (final_text or None, reason it stopped)."""
    messages = [{"role": "system", "content": "Use the tools when they help. Answer briefly."},
                {"role": "user", "content": task}]
    seen = set()
    for step in range(1, MAX_STEPS + 1):
        msg = chat(messages)
        calls = msg.get("tool_calls") or []
        if not calls:
            return msg.get("content"), "answered"
        messages.append({"role": "assistant", "content": msg.get("content") or "", "tool_calls": calls})
        for call in calls:
            key = (call["function"]["name"], call["function"].get("arguments") or "{}")
            if key in seen:
                return None, f"stopped: repeated call to {key[0]} with the same arguments"
            seen.add(key)
            result = run_tool(call, approve)
            log(f"step {step}: {key[0]}({key[1]}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": call.get("id", ""), "content": str(result)})
    return None, f"stopped: reached {MAX_STEPS} steps"


def ask_person(name, args):
    return input(f"Allow {name}({json.dumps(args)})? [y/N] ").strip().lower() == "y"


if __name__ == "__main__":
    answer, reason = run(" ".join(sys.argv[1:]) or "What is 17 * 23?", approve=ask_person)
    print(answer if answer is not None else reason)
