from agno.vectordb.pgvector import PgVector
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.embedder.sentence_transformer import SentenceTransformerEmbedder
from app.config import DATABASE_URL

local_embedder = SentenceTransformerEmbedder(id="BAAI/bge-small-en-v1.5")
vector_db = PgVector(
    table_name="agent_knowledge_base",
    db_url=DATABASE_URL,
    embedder=local_embedder
)

# knowledge base wraps the vector DB to provide RAG tools to the agent
knowledge_base = Knowledge(
    vector_db=vector_db,
    # num_documents=5  # Optional: limits the number of retrieved documents for RAG
)