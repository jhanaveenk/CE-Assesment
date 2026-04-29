import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from .state import AgentState
from .tools import fetch_country_data
from .prompts import INTENT_PROMPT, SYNTHESIS_PROMPT

load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def intent_node(state: AgentState) -> AgentState:
    """Node 1: Parse country + fields from user query."""
    prompt = INTENT_PROMPT.format(query=state["user_query"])
    result = llm.invoke(prompt)
    parsed = json.loads(result.content)
    return {**state, "country": parsed["country"], "fields": parsed["fields"]}

def tool_node(state: AgentState) -> AgentState:
    """Node 2: Call the REST Countries API."""
    if not state.get("country"):
        return {**state, "error": "No country identified"}
    data = fetch_country_data.invoke(state["country"])
    if "error" in data:
        return {**state, "error": data["error"]}
    fields_map = {
        "capital": data.get("capital", ["N/A"])[0],
        "population": data.get("population"),
        "currency": list(data.get("currencies", {}).keys()),
        "languages": list(data.get("languages", {}).values()),
        "region": data.get("region"),
        "area": data.get("area"),
        "flag": data.get("flags", {}).get("png"),
    }
    relevant = {f: fields_map[f] for f in state["fields"] if f in fields_map}
    return {**state, "api_data": relevant}

def synthesis_node(state: AgentState) -> AgentState:
    """Node 3: Generate a natural language answer."""
    if state.get("error"):
        return {**state, "answer": f"Sorry, I couldn't find that: {state['error']}"}
    prompt = SYNTHESIS_PROMPT.format(
        query=state["user_query"], data=state["api_data"]
    )
    result = llm.invoke(prompt)
    return {**state, "answer": result.content}