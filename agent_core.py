from typing import Annotated
from typing_extensions import TypedDict
from dotenv import load_dotenv
from langchain_core.messages import AnyMessage, HumanMessage
from langchain.chat_models import init_chat_model
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

load_dotenv()


class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


llm            = init_chat_model("groq:llama-3.3-70b-versatile")
tools          = [TavilySearchResults(max_results=3)]
llm_with_tools = llm.bind_tools(tools)


def agent_node(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


def should_continue(state: State):
    last = state["messages"][-1]
    return "tools" if last.tool_calls else END


def build_graph():
    graph = StateGraph(State)
    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(tools))
    graph.add_edge(START, "agent")
    graph.add_conditional_edges("agent", should_continue)
    graph.add_edge("tools", "agent")
    return graph.compile()


def run(question: str) -> str:
    app = build_graph()
    result = app.invoke({"messages": [HumanMessage(question)]})
    return result["messages"][-1].content


def stream_steps(question: str):
    app = build_graph()
    for step in app.stream({"messages": [HumanMessage(question)]}):
        yield step