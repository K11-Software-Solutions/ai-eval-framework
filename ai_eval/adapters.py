"""Turn agent-framework run logs into DeepEval test-case fields."""

from __future__ import annotations

import json

from deepeval.test_case import ToolCall


def tool_calls_from_smolagents(agent) -> list[ToolCall]:
    """Read the tool calls a smolagents agent made during its last run (final_answer excluded)."""
    calls: list[ToolCall] = []
    for step in getattr(agent.memory, "steps", []):
        for tc in getattr(step, "tool_calls", None) or []:
            if tc.name == "final_answer":
                continue
            args = tc.arguments
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except json.JSONDecodeError:
                    args = {"raw": args}
            calls.append(ToolCall(
                name=tc.name,
                input_parameters=args if isinstance(args, dict) else {"value": args},
                output=getattr(step, "observations", None),
            ))
    return calls
