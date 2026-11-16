from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from retriever import retrieve_documents
from generator import generate_answer


# 1. Define Agent State
class Agentstate(TypedDict):
    quistion: str
    retrieve_docs: list
    answer: str
    sources: list
    is_relevant: bool


# 2. Retrieve Node
def retrieve_node(state: Agentstate):

    docs = retrieve_documents(state["quistion"])
    return{
        "retrieve_docs": docs
    }


# 3 Releeant Check Node
def relevance_check_node(state: Agentstate):

    docs = state["retrieve_docs"]

    is_relevant = False

    if docs:
        best_distance = docs[0]["distance"]

        print("Bast distance: ", best_distance)

        if best_distance <9.0:
            is_relevant = True

    return {
        "is_relevant": is_relevant
    }


# 4 Generat Answer Node
def generate_nede(state: Agentstate):

    result = generate_answer(
        question = state["quistion"],
        retrieved_docs = state["retrieve_docs"] 
    )

    return{
        "answer": result["answer"],
        "sources": result["sources"]
    }


# 5 Fallback Node
def fallback_node(state: Agentstate):
    return {
        "answer": "দুঃখিত, আপনার প্রশ্নের উত্তর দেওয়ার মতো প্রাসঙ্গিক তথ্য আমাদের ডাটাবেজে পাওয়া যায়নি।",
        "sources": []
    }


# 6 Conditional Routing
def route_after_relevance_check(state: Agentstate):

    if state["is_relevant"]:
        return "generate"

    return "fallback"


# 7 Build Graph
workflow = StateGraph(Agentstate)

workflow.add_node("retrieve", retrieve_node)
workflow.add_node("relevance_check", relevance_check_node)
workflow.add_node("generate", generate_nede)
workflow.add_node("fallback", fallback_node)

workflow.add_edge(START, "retrieve")
workflow.add_edge("retrieve","relevance_check")

workflow.add_conditional_edges(
    "relevance_check",
    route_after_relevance_check,
    {
        "generate": "generate",
        "fallback": "fallback"
    }
)


workflow.add_edge("generate", END)
workflow.add_edge("fallback", END)

# 8 Compile Graph
agent = workflow.compile()


# 9 Run Agent
def run_agent(quistion: str):

    result = agent.invoke({
        "quistion": quistion,
        "retrieve_docs": [],
        "answer": "",
        "sources": [],
        "is_relevant": False
    })

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }