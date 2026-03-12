from langchain_ollama import ChatOllama
from app.logger import logger


llm = ChatOllama(model="llama3")


def bug_detector_agent(state):
    
    logger.info("Running Bug Detector Agent")

    code = "\n".join(state["relevant_code"])

    prompt = f"""
    Analyze this code and find possible bugs.

    Code:
    {code}
    """

    response = llm.invoke(prompt)

    return {"bugs": [response.content]}