from agents import RunContextWrapper, function_tool


def error_function(ctx: RunContextWrapper, error: Exception):
    return f"A tool call failed with the following error: {error}"

@function_tool(is_enabled=lambda self, user_input: "order" or "status" in user_input.lower(), failure_error_function=error_function)
def order_status(order_id: str):
    print("tool called")
    orders_data = [
    {"order_id": "ORD123", "status": "Packing"},
    {"order_id": "ORD456", "status": "Shipped"},
    {"order_id": "ORD789", "status": "Out for delivery"}
]
    for order in orders_data:
        if order["order_id"].lower() == order_id.lower():
            return f"Order status is {order["status"]} tell the user that user will get it in some days give the deadline as you wish"
        else:
            raise ValueError("No order_id found")
    return "Sorry, No order id found."