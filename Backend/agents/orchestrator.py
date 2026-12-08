from typing import Literal
from pydantic import BaseModel

from langchain_core.messages import SystemMessage
from services.llm import llm


# RoutingDecision is a pydantic model class
class RoutingDecision(BaseModel):
    route: Literal["direct" , "deep_agent"]      # literal is a special form provided by pyhtons typing mpdile and it tells the pydantic that route can only have the specified values

structuredllm = llm.with_structured_output(RoutingDecision)
# it declares the structure of the llm output

# Routing decision
def orchestrator(state):
    print("orchestrator runned")
    response = structuredllm.invoke([SystemMessage(content="""Route the user's latest message. Use earlier messages only for context.

deep_agent: the task needs live or sourced information, complex coding, or the user's own connected data.
- Live or sourced info: current prices or availability, latest models, versions or news, "search for", up-to-date comparisons, answers that need source links.
- Complex coding: anything that needs more than one file, a backend or database, an API, authentication, a framework project (React, FastAPI, etc.), or an architecture or design plan. Also large refactors and debugging across several files.
- Connected data: questions about the user's own GitHub repos or files.

direct: everything else. That includes basic coding (short scripts, single functions, small fixes, explaining code, syntax questions, simple examples), explanations, math, writing, advice, chat, and follow-ups that can be answered from the conversation so far (e.g. "summarize that", "which one is best from your list?").
Building a simple single-file program (a to-do list, calculator, game, small script, or a single HTML file) is basic coding, so choose direct.

If a follow-up asks for new facts that are not already in the conversation, choose deep_agent. If unsure, choose direct..""") , * state["messages"]])
    return  {"route" : response.route}
# this will update the state bro
# LLM will look at the newest message because of the prompt but i changed it now we are givign full context so the llm will make the accurate decision while routing


