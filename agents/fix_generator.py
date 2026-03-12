from langchain_ollama import ChatOllama
from app.logger import logger


llm = ChatOllama(model="llama3")

def fix_generator_agent(state):
    logger.info("Running Fix Generator Agent")

    bugs = state["bugs"]

    prompt = f"""
    Suggest fixes for these bugs:

    {bugs}
    """

    response = llm.invoke(prompt)

    return {"fixes": [response.content]}