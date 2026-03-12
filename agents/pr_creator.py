from github import Github
import os
from app.logger import logger



def pr_creator_agent(state):
    logger.info("Running PR Creator Agent")

    print("Running PR Creator Agent")

    # If fix not verified → skip
    if not state["fix_verified"]:
        return {"pr_url": "Fix not verified. PR not created."}

    repo_url = state["repo_url"]

    # Only allow PR if repo belongs to you
    if "github.com/tahag" not in repo_url:
        return {"pr_url": "Skipping PR creation (not your repository)"}

    token = os.getenv("GITHUB_TOKEN")

    g = Github(token)

    repo_name = repo_url.replace("https://github.com/", "")

    repo = g.get_repo(repo_name)

    fixes = state["fixes"]

    pr = repo.create_pull(
        title="AI Generated Bug Fix",
        body=str(fixes),
        head="ai-bug-fix",
        base="main"
    )

    return {
        "pr_url": pr.html_url
    }