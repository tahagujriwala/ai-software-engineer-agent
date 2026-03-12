from tools.code_vector_store import build_vector_store
from app.logger import logger



def code_indexer_agent(state):
    logger.info("Running Code Indexer Agent")

    files = state["files"]

    vector_db = build_vector_store(files)

    return {
        "vector_db": vector_db
    }