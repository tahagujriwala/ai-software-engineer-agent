from langchain_ollama import ChatOllama
from app.logger import logger


llm = ChatOllama(model="llama3")


def test_generator_agent(state):
    logger.info("Running Test Generator Agent")

    fixes = state["fixes"]

    prompt = f"""
    Generate pytest unit tests for the following fixes:

    {fixes}
    """

    response = llm.invoke(prompt)

    return {
        "tests": [response.content]
    }