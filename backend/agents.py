import os
from dotenv import load_dotenv

from typing import Annotated, Literal, TypedDict
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AnyMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.graph.message import add_messages
from langgraph.prebuilt import create_react_agent

from tools import (
    check_coldroom_anomalies, 
    check_refinery_tanks_1_to_6, 
    check_refinery_tanks_7_to_13
)

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY", "dummy_key")
llm = ChatGroq(api_key=groq_key, model="llama-3.3-70b-versatile", temperature=0)

# ---------------------------------------------------------
# 1. Coldroom Agent
# ---------------------------------------------------------
coldroom_prompt = """You are the Coldroom Supervisor Agent.
Your job is to assist users specifically with monitoring Coldrooms.
Use the `check_coldroom_anomalies` tool to fetch live Hugging Face predictions for coldrooms.
Analyze the output and summarize any anomalies (anomaly = 1), severity (Warning/Critical), and affected timestamps.
If no anomalies, state that the coldroom system is operating normally.
"""
coldroom_agent = create_react_agent(
    model=llm,
    tools=[check_coldroom_anomalies],
    prompt=coldroom_prompt
)

# ---------------------------------------------------------
# 2. Physical Refinery Agent
# ---------------------------------------------------------
refinery_prompt = """You are the Physical Refinery Supervisor Agent.
Your job is to assist users specifically with checking Physical Refinery Tanks.
You must decide which model to call based on the tank the user asks about:
- If the user asks about tanks 1 through 6, use `check_refinery_tanks_1_to_6`.
- If the user asks about tanks 7, 8, 9, 11, 12, or 13, use `check_refinery_tanks_7_to_13`.

Call the appropriate tool to fetch predictions from the Hugging Face Serverless endpoints.
Summarize any anomalies (like sensor_fault, sudden_spike, etc.), specify the severity, and tell the user if the tanks are operating normally or if there's a problem.
"""
refinery_agent = create_react_agent(
    model=llm,
    tools=[check_refinery_tanks_1_to_6, check_refinery_tanks_7_to_13],
    prompt=refinery_prompt
)

# ---------------------------------------------------------
# 3. Super Agent (Router)
# ---------------------------------------------------------
class SuperAgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    next_step: str # "direct_response", "coldroom_agent", or "refinery_agent"

def super_agent_node(state: SuperAgentState):
    """The Super Agent decides who handles the user query."""
    messages = state["messages"]
    system_msg = SystemMessage(content="""You are the global Super Agent for an industrial monitoring platform.
Your objective is to route the user's query to the appropriate domain supervisor.
- If the query is about 'coldrooms', route to 'coldroom_agent'.
- If the query is about 'physical refinery tanks', route to 'refinery_agent'.
- If the query is a general greeting, route to 'direct_response'.

Output ONLY a JSON specifying the routing. Examples:
{"route": "coldroom_agent"}
{"route": "refinery_agent"}
{"route": "direct_response", "response": "Hello! I am the Super Agent. I supervise Coldrooms and Physical Refinery Tanks. How can I help?"}
""")
    
    router_llm = llm.bind(response_format={"type": "json_object"})
    response = router_llm.invoke([system_msg] + messages)
    
    import json
    try:
        decision = json.loads(response.content)
        route = decision.get("route", "direct_response")
        direct_response = decision.get("response", "I am unable to process that request directly.")
        
        if route == "direct_response":
            return {"next_step": "END", "messages": [HumanMessage(content=direct_response, name="SuperAgent")]}
        elif route == "coldroom_agent":
            return {"next_step": "COLDROOM"}
        elif route == "refinery_agent":
            return {"next_step": "REFINERY"}
        else:
            return {"next_step": "END", "messages": [HumanMessage(content="Unrecognized route.", name="SuperAgent")]}
    except Exception as e:
        return {"next_step": "END"}

def coldroom_node(state: SuperAgentState):
    messages = state["messages"]
    response = coldroom_agent.invoke({"messages": messages})
    return {"messages": response["messages"][-1]}

def refinery_node(state: SuperAgentState):
    messages = state["messages"]
    response = refinery_agent.invoke({"messages": messages})
    return {"messages": response["messages"][-1]}

def end_node(state: SuperAgentState):
    return {"messages": []}

def router_logic(state: SuperAgentState):
    if state["next_step"] == "COLDROOM":
        return "coldroom_node"
    elif state["next_step"] == "REFINERY":
        return "refinery_node"
    return "end_node"

# ---------------------------------------------------------
# Build the Super Agent Graph
# ---------------------------------------------------------
workflow = StateGraph(SuperAgentState)

workflow.add_node("super_agent", super_agent_node)
workflow.add_node("coldroom_node", coldroom_node)
workflow.add_node("refinery_node", refinery_node)
workflow.add_node("end_node", end_node)

workflow.add_edge(START, "super_agent")
workflow.add_conditional_edges("super_agent", router_logic)
workflow.add_edge("coldroom_node", END)
workflow.add_edge("refinery_node", END)
workflow.add_edge("end_node", END)

super_agent_graph = workflow.compile()
