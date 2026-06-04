from agno.storage.agent.postgres import PostgresAgentStorage
from app.config import DATABASE_URL

# create a table called 'agent_sessions' 
# JSONB column to store the conversation history.
agent_storage = PostgresAgentStorage(
    table_name="agent_sessions",
    db_url=DATABASE_URL
)