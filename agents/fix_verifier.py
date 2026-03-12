from langchain_ollama import ChatOllama
from app.logger import logger


llm = ChatOllama(model="llama3")


def fix_verifier_agent(state):
    logger.info("Running Fix Verifier Agent")

    bugs = state["bugs"]
    fixes = state["fixes"]
    code = "\n".join(state["relevant_code"])

    prompt = f"""
    Original Code:
    {code}

    Bugs Found:
    {bugs}

    Proposed Fix:
    {fixes}

    Does this fix correctly resolve the bug?

    Answer only:
    YES or NO
    """

    response = llm.invoke(prompt)

    answer = response.content.strip().upper()

    verified = "YES" in answer

    return {
        "fix_verified": verified
    }