from agno.tools.tavily import TavilyTools

# Tavily toolkit
web_search_tool = TavilyTools(
    search=True,       
    search_depth="basic",  # basic is fast; advanced is slower but deeper
    max_tokens=4000,       # Caps the returned text. TTS doesn't get overwhelmed
    include_answer=False   # let llm generate the final answer, not Tavily
)