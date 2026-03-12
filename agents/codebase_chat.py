from langchain_ollama import ChatOllama
from tools.code_vector_store import search_code
from app.logger import logger


llm = ChatOllama(model="llama3")


def codebase_chat_agent(state):
    logger.info("Running Codebase Chat Agent")

    vector_db = state["vector_db"]

    question = state["question"]

    relevant_code = search_code(vector_db, question)

    code_context = "\n".join(relevant_code)

    prompt = f"""
    You are a software engineer analyzing a codebase.

    Code Context:
    {code_context}

    Question:
    {question}

    Provide a clear answer.
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }