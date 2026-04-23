from langgraph.graph import StateGraph
from modules.router import route_query
from modules.retriever import get_retriever
from modules.llm import get_llm
from modules.hitl import human_review

retriever = get_retriever()
llm = get_llm()


def router_node(state):
    query = state.get("query", "")
    route = route_query(query)
    return {**state, "route": route}

def retrieve(state):
    query = state.get("query", "")
    docs = retriever.invoke(query)
    return {**state, "context": docs}

def generate(state):
    context_docs = state.get("context", [])
    query = state.get("query", "")

    context = "\n".join([doc.page_content for doc in context_docs])

    prompt = f"""
    Answer using the context below:

    {context}

    Question: {query}
    """

    response = llm.invoke(prompt)
    return {**state, "response": response}

def greet(state):
    return {**state, "response": "Hello! How can I help you today?"}

def policy(state):
    return {**state, "response": "Please check the policy section in your document."}


def hitl_step(state):
    response = state.get("response", "")
    reviewed = human_review(response)
    return {**state, "response": reviewed}

def build_graph():
    builder = StateGraph(dict)

    builder.add_node("router", router_node)
    builder.add_node("retrieve", retrieve)
    builder.add_node("generate", generate)
    builder.add_node("greet", greet)
    builder.add_node("policy", policy)
    builder.add_node("hitl", hitl_step)

    builder.set_entry_point("router")

    builder.add_conditional_edges(
        "router",
        lambda state: state.get("route", "rag"),
        {
            "greeting": "greet",
            "policy": "policy",
            "rag": "retrieve"
        }
    )

    builder.add_edge("retrieve", "generate")
    builder.add_edge("generate", "hitl")

    builder.set_finish_point("hitl")

    return builder.compile()