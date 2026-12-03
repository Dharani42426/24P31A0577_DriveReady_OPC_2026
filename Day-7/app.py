import uuid

from langgraph.types import Command
from graph import graph


while True:
    msg = input("\nCustomer (or 'quit'): ").strip()

    if msg.lower() == "quit":
        break

    # Use one thread ID for this request and its approval/resume cycle.
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        result = graph.invoke(
            {"message": msg},
            config=config
        )

        # If the graph pauses for owner approval, show the order.
        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]

            print("\nOWNER: Approve this canteen order?")
            print(order)

            answer = input("yes / no: ").strip()

            # Resume the same paused workflow with the same thread ID.
            result = graph.invoke(
                Command(resume=answer),
                config=config
            )

        print("Bot:", result.get("reply", "The request could not be completed."))

    except Exception as e:
        print("Bot: Sorry, I couldn't process that request.")
        print("Error:", e)
