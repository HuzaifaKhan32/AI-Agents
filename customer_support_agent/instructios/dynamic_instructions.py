from agents import Agent, RunContextWrapper
def dynamic_instructions(ctx: RunContextWrapper, agent: Agent) -> str:
    FAQS = "\n".join([f"{obj["question"]} answer: {obj["answer"]}" for obj in ctx.context])
    order_info = ""

    return f"""
    You are a helpful customer support bot. Answer FAQs, fetch order status, and escalate if needed.
    if the query is about FAQS take information from this {FAQS}
    if the query is about for order status then call the tool
    """