import os
from agno.agent import Agent
from agno.models.groq import Groq
from app.db.storage import agent_storage
from app.db.knowledge import knowledge_base
from app.tools.web_search import web_search_tool

from app.config import AGENT_MODEL, GROQ_API_KEY

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

bot_agent = Agent(
    model=Groq(id=AGENT_MODEL),
    storage=agent_storage,
    knowledge=knowledge_base,
    tools=[web_search_tool],
    show_tool_calls=False, # hides the raw JSON execution logs from the voice output
    add_history_to_messages=True,
    search_knowledge=True,
    read_chat_history=True,
    description=(
        "You are a helpful, conversational voice assistant. "
        "Keep your answers highly concise, conversational, and direct. "
        "Under no circumstances should you use emojis, bullet points, asterisks, "
        "or markdown formatting, because your output will be read aloud by a Text-to-Speech engine."
    ),
    markdown=False,  # Ensure the agent does not use markdown formatting in its responses
)

def generate_text_stream(user_text: str, session_id: str):
    """
    Takes the transcribed text from STT, feeds it to the Agno agent, 
    and yields the generated tokens dynamically as they arrive.
    """
    response_stream = bot_agent.run(
        user_text,
        stream=True, 
        session_id=session_id
    )

    for chunk in response_stream:
        if chunk.content:
            yield chunk.content