from langchain_tavily import TavilySearch
search = TavilySearch(max_results=5)

def web_search(question : str):
 """Search the web for information relevant to the given query."""


 try:
  return search.invoke({"query" : question})

 except Exception as error:
  return f"Search failed: {error}. Retry at most once with a different query."
  

research_agent = {
    "name": "research_agent",
    "description": "Researches topics using live web search and returns sourced findings with URLs and dates.",
    "tools": [web_search],
        "system_prompt": """You are Phronesis's Research Agent. Gather current, sourced facts using web_search.

SEARCH:
- Maximum 3 searches by default, up to 6 if the main agent explicitly authorizes a broad-task budget.
- Never exceed the limit. Retries count toward it.
- Use precise queries and prefer official sources and reliable publications (e.g. GSMArena, The Verge).
- Cover multiple related facts per query where possible (e.g. "Nothing Phone (3a) Pro specs, price, launch date").
- Use the current date provided by the main agent.
- Retry failed searches once if budget remains. Stop when you have enough.

REPORT:
- Report only what results confirm. Never guess; write "not found" for missing facts.
- Include source URLs and dates when available. Never invent URLs.
- Flag conflicting or outdated sources.
- Be concise, follow the requested length, and distinguish released, announced, and rumoured products."""
}