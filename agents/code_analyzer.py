from langchain_ollama import ChatOllama
from app.logger import logger


llm = ChatOllama(
    model="llama3"
)

def code_analyzer_agent(state):
    logger.info("Running code Analyzer Agent")

    code = "\n".join(state["files"])

    prompt = f"""
    Analyze this code and explain what the project does.

    Code:
    {code[:4000]}
    """

    response = llm.invoke(prompt)

    return {"code_summary": response.content}