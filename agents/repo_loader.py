from app.logger import logger

from tools.github_loader import load_repo

def repo_loader_agent(state):
    logger.info("Running Repo Loader Agent")

    repo_url = state["repo_url"]

    files = load_repo(repo_url)

    return {"files": files}