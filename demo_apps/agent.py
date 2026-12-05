"""Demo 3: a tool-using support agent built with Hugging Face smolagents."""

from __future__ import annotations

from deepeval.test_case import ToolCall

from ai_eval.adapters import tool_calls_from_smolagents

ORDERS = {
    "A123": "Delivered on Nov 25",
    "B456": "In transit, arriving Dec 8",
    "C789": "Cancelled by customer",
}


def get_order_status(order_id: str) -> str:
    """Look up the shipping status of an order.

    Args:
        order_id: The order identifier, e.g. 'A123'.
    """
    return ORDERS.get(order_id.strip().upper(), "Order not found")


def calculate_refund(amount: float, days_since_delivery: int) -> str:
    """Calculate the refund for a returned item under store policy.

    Args:
        amount: The price paid for the item, in dollars.
        days_since_delivery: Days between delivery and the return request.
    """
    if days_since_delivery <= 30:
        return f"Full refund: ${amount:.2f}"
    if days_since_delivery <= 60:
        return f"Store credit: ${amount * 0.5:.2f}"
    return "Not eligible for a refund (more than 60 days)"


class SupportAgent:
    def __init__(self, agent_model, max_steps: int = 6):
        from smolagents import ToolCallingAgent, tool

        self.agent = ToolCallingAgent(
            tools=[tool(get_order_status), tool(calculate_refund)],
            model=agent_model,
            max_steps=max_steps,
            verbosity_level=0,
        )

    def run(self, task: str) -> tuple[str, list[ToolCall]]:
        result = self.agent.run(task, reset=True)
        return str(result), tool_calls_from_smolagents(self.agent)
