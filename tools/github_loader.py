import os
import shutil
import stat
from git import Repo
from app.logger import logger


def handle_remove_readonly(func, path, exc):
    """Fix for Windows permission issues."""
    os.chmod(path, stat.S_IWRITE)
    func(path)


def load_repo(repo_url):

    repo_name = repo_url.split("/")[-1]

    repo_path = f"./repos/{repo_name}"

    # Clone only if repo not cached
    if not os.path.exists(repo_path):

        logger.info("Repository not cached. Cloning repo.")

        Repo.clone_from(repo_url, repo_path)

    else:

        logger.info("Repository already cached. Using local copy.")

    files = []

    for root, _, filenames in os.walk(repo_path):

        for f in filenames:

            if f.endswith(".py") and "docs" not in root and "tests" not in root:

                path = os.path.join(root, f)

                with open(path, "r", encoding="utf-8") as file:
                    files.append(file.read())

    logger.info(f"Loaded {len(files)} python files")

    return files