from tools.code_vector_store import search_code
from app.logger import logger



def code_retriever_agent(state):
    logger.info("Running Code Retriever Agent")

    vector_db = state["vector_db"]

    query = "Find potential bugs in the code"

    relevant_code = search_code(vector_db, query)

    return {
        "relevant_code": relevant_code
    }