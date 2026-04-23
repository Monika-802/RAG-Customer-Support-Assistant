def route_query(query):
    query = query.lower()

    if "refund" in query or "cancel" in query:
        return "policy"
    elif "hello" in query or "hi" in query:
        return "greeting"
    else:
        return "rag"