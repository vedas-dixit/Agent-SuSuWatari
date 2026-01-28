from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage
from typing import TypedDict, Annotated
import operator
from tools.tools import tools
import json

class State(TypedDict):
    task_steps: list[str]
    current_step_index: int          # Track progress
    search_results: Annotated[list, operator.add]  # Accumulates
    summaries: Annotated[list, operator.add]       # Each iteration adds one
    final_report: str                # Only written at end in the form of markdown

def node_query_analyzer(state: State): # this will only run once 
    """Analyze query and break into steps"""

    prompt = f"""Break this research query into 2-7 specific search steps. 
    Query: {state["user_query"]}
    Respond with ONLY a JSON array of strings, like:
    ["search for X", "find Y", "look up Z"]
    """
    llm = ChatOllama(model="qewn3:8b")
    response = llm.invoke([
        SystemMessage(content="You are a research planner. Be specific and concise."),
        HumanMessage(content=prompt),
    ])
    try:
        steps = json.loads(response.content)
    except:
        steps = state["user_query"]
        
    print(f"Generated {len(steps)} steps: {steps}")
    return {
        "task_steps": steps,
        "current_step_index": 0
    }


def node_executer(state: State):
    """Execute current step using tools"""
    
    current_step = state["task_steps"][state["current_step_index"]]
    
    # 1. Setup LLM with tools
    llm = ChatOllama(model="qwen3:8b")
    llm_with_tools = llm.bind_tools(tools)  # returns new llm, doesn't modify
    
    # 2. Ask LLM what tool to use
    response = llm_with_tools.invoke([
        SystemMessage(content="You're a stock researcher. Use the available tools to complete the task."),
        HumanMessage(content=f"Complete this step: {current_step}")
    ])

    if response.tool_calls:
        tool_call = response.tool_calls[0]  
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        
        print(f"🔧 LLM wants to call: {tool_name}({tool_args})")
        
   


def node_review(state: State):
    """review the current step and executed and decide whether to incriment the step count or no o exit of state["current_step_index"] == len(state["task_steps"])"""
    #NOTE this node will review in this order:
    # review if the current_step and result is good enough to proceed to next step
    # if current step is the last step as per the count, dont incriment go to render node
    #i believe this node will do the markdown saveing as its reviewing every step no?
    # pass



if __name__ == "__main__":
    
    pass