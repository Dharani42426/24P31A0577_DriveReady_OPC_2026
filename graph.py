from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


# 1. Define the canteen order format.
class Order(BaseModel):
    name: str = Field(description="Customer's name")
    item: Literal[
        "veg meal",
        "masala dosa",
        "idli",
        "samosa",
        "tea",
        "coffee"
    ]
    qty: int = Field(ge=1, le=50)
    date: str = Field(description="Preferred pickup date")
    pickup_time: str = Field(description="Preferred pickup time")


# 2. Define the shared graph information.
class CanteenState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


# 3. Sales/order-taking node.
def sales(state: CanteenState) -> dict:
    order = extractor.invoke(state["message"])

    order_data = order.model_dump()
    order_data["total"] = MENU[order.item] * order.qty

    return {"order": order_data}


# 4. Owner approval node.
def owner_approval(state: CanteenState) -> dict:
    decision = interrupt({
        "question": "Does the owner approve this canteen order?",
        "order": state["order"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")
    return {"approved": approved}


# 5. Operations node: save only after approval.
def operations(state: CanteenState) -> dict:
    order = state["order"]
    save_order(order)

    return {
        "reply": (
            f"Order approved, {order['name']}! "
            f"{order['qty']} x {order['item']} "
            f"for {order['date']} at {order['pickup_time']}. "
            f"Demo total: Rs. {order['total']}."
        )
    }


# 6. Decline node.
def decline(state: CanteenState) -> dict:
    return {
        "reply": (
            "Sorry, this order was not approved. "
            "It has not been added to the orders file."
        )
    }


# 7. Select the next node after owner approval.
def after_approval(state: CanteenState) -> str:
    if state["approved"]:
        return "operations"
    return "decline"


# 8. Build and compile the graph.
builder = StateGraph(CanteenState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

# InMemorySaver keeps the paused state available while this app is running.
graph = builder.compile(checkpointer=InMemorySaver())
