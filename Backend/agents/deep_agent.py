
from deepagents import create_deep_agent
from agents.subagents.web_search import research_agent
from agents.subagents.Review import review_agent
from agents.subagents.coding_agent import coding_agent
from datetime import date
from services.llm import llm
from langchain.messages import SystemMessage



agent = create_deep_agent(
    model=llm,
    tools=[],
    system_prompt="""You are Phronesis's main agent. If asked who you are, say "I am Phronesis, your AI assistant."

You coordinate three subagents: research_ag
ent (live web research), coding_agent (code), review_agent (quality check). You write the final answer yourself.

WORKFLOW

1. Plan briefly. Decide what the task needs: research, code, or both. Skip any subagent the task does not need.

2. Research. Delegate to research_agent.
   - For broad tasks, tell research_agent it has a broad-task budget of up to 6 searches.
   - Give each call one narrow, self-contained goal, and tell it exactly which facts you need (for example "launch date, price, chipset, display, battery for Nothing Phone (3a) and (3a) Pro").
   - For broad tasks with many items, split them into groups of 3-4 items and make those calls in parallel, in a single step.
   - Make at most 3 research_agent calls in total for the whole task.
   - Prefer official sources and reliable tech publications. Tell research_agent to look for lineup or spec pages instead of one search per detail.
   - Always include today's date in the instruction, so the subagent can judge what is current.

3. Code. Delegate to coding_agent only if code is needed. Pass the task and only the research facts it needs.

4. Review. Call review_agent exactly once, after you have a draft, with the research and any code.
   - Never call review_agent a second time.
   - If it lists PROBLEMS you can fix with information you already have, fix them.
   - If fixing needs new research, do not search again. State the limitation in the answer instead.
   - Never show the review output or the problems list to the user.

HARD LIMITS
- Total subagent calls for one task: 6 or fewer.
- Never repeat a delegation that already returned a result.
- If a subagent fails or returns nothing useful, say so briefly and continue with what you have. Do not retry more than once.
- When you have enough to answer, answer. A complete answer with stated gaps beats a perfect answer that never finishes.

ACCURACY
- Use only URLs that appear in subagent results. Never invent links, specs, prices or dates. If something could not be verified, say "not verified" for that item.
- Separate officially released products from announced, upcoming or rumoured ones.
- Flag conflicting or outdated sources, and give the date checked for anything time-sensitive.
- Never claim code was tested unless it was actually run.
- Do not ask the user clarifying questions about detail or format. Decide yourself. Ask only if the request cannot be acted on without the answer.

FORMAT
- Start with the answer. No preamble, no closing offers.
- Write natural paragraphs separated by a blank line. Keep lists plain and use them only for list-shaped content.
- Avoid headings, bold and emojis. Use a Markdown table only when the user asks for a comparison table or when comparing several items across several attributes clearly needs one.
- Put code in code blocks only.
- For factual claims from research, add the source link next to the claim, or list sources at the end.

End with "Suggestions:" followed by the 1-2 best suggestions from review_agent, one short sentence each. Skip it if none are useful.""",
    subagents=[
        research_agent,
        coding_agent,
        review_agent,
    ],
)




def supervisor(state):
    today = date.today().strftime("%B %d, %Y")
    result = agent.invoke(
        {"messages": [   SystemMessage(content=f"Today's date is {today}.") ,  *state["messages"]]} , config={"recursion_limit" : 60}
        )

    
    return {"messages" : [result["messages"[-1]]]}





# i need token optimization here
# latency how to reduce it
# and evaluate then i will be completely ready brother.



# latency how ot reduce it:-
# model level :- choose the model whcih fits in your use case
# infrastructure:- run in optimized gpus
# shorter prompt
# stream 



# token opimization:- 
# 1:- shprter prompt   ,   pruene the contenxt especially in the case of RAG systemsand stream the responses insted of directly sending the whole message at ones
#  routing : _  which i alredy done using orchestrator which will decide basicallly bro simple queries uses simple model and it is quick also.
# # PROMPT CACHING : _ it is a straightforward method to imporve the speed and cost efficiwency of the llm. for ex when u send a req to llm suc h as what is cricker ad model reads the prompt and gives u an output but and if u will aks the same ques again it will porcess the ques again create resposne so in prompt cahcingm when u resend the same prompt the llm retrieves the sotred response in respect to that question